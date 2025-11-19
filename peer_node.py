import asyncio
import aiohttp
import logging
import threading
import argparse
import sys

logging.basicConfig(level=logging.INFO)

class PeerNode:
    def __init__(self, peer_id, index_server_url):
        self.peer_id = peer_id
        self.index_server_url = index_server_url
        self.topics = {}
        self.actions = []

    async def host_topic(self, topic):
        if topic in self.topics:
            logging.info(f"Topic '{topic}' is already hosted.")
            return
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.index_server_url}/query", params={'topic': topic}) as response:
                    peers = await response.json()
                    if self.peer_id in peers:
                        logging.info(f"Topic '{topic}' already registered by this peer.")
                        return
            self.topics[topic] = []
            await self.register_topic(topic)
            self.actions.append(["Host", topic])
            logging.info(f"Hosting topic: {topic}")
        except aiohttp.ClientConnectorError as e:
            logging.error(f"Failed to host topic: {topic}. Error: {e}")

    async def delete_topic(self, topic):
        try:
            if topic in self.topics:
                del self.topics[topic]
                await self.unregister_topic(topic)
                self.actions.append(["Delete", topic])
                logging.info(f"Deleted topic: {topic}")
            else:
                logging.info(f"Topic '{topic}' does not exist.")
        except aiohttp.ClientConnectorError as e:
            logging.error(f"Failed to delete topic: {topic}. Error: {e}")

    async def register_topic(self, topic):
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.index_server_url}/register", json={'peer_id': self.peer_id, 'topic': topic}) as response:
                logging.info(await response.text())

    async def unregister_topic(self, topic):
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.index_server_url}/unregister", json={'peer_id': self.peer_id, 'topic': topic}) as response:
                logging.info(await response.text())

    async def query_topic(self, topic):
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.index_server_url}/query", params={'topic': topic}) as response:
                    result = await response.json()
                    self.actions.append(["Query", topic])
                    logging.info(f"Query result for topic '{topic}': {result}")
                    return result
        except aiohttp.ClientConnectorError as e:
            logging.error(f"Failed to query topic: {topic}. Error: {e}")

    async def unregister_all_topics(self):
        for topic in list(self.topics.keys()):
            await self.unregister_topic(topic)

    def log_event(self, event):
        logging.info(f"{event}")

    def display_actions(self):
        for action in self.actions:
            logging.info(f"Action: {action[0]}, Topic: {action[1]}")
        print("Actions logged.")

async def run_peer(peer_id, index_server_url):
    peer = PeerNode(peer_id, index_server_url)
    try:
        while True:
            action = input("Enter action (host, delete, query, exit): ").strip().lower()
            if action == "host":
                topic = input("Enter topic to host: ").strip()
                await peer.host_topic(topic)
            elif action == "delete":
                topic = input("Enter topic to delete: ").strip()
                await peer.delete_topic(topic)
            elif action == "query":
                topic = input("Enter topic to query: ").strip()
                await peer.query_topic(topic)
            elif action == "exit":
                peer.display_actions()
                break
            else:
                print("Invalid action. Please enter 'host', 'delete', 'query', or 'exit'.")
    finally:
        await peer.unregister_all_topics()

def start_peer(peer_id, index_server_url):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(run_peer(peer_id, index_server_url))
    loop.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Peer Node for Topic Hosting")
    parser.add_argument("--peer-id", type=str, required=True, help="Unique identifier for the peer")
    parser.add_argument("--index-server-url", type=str, required=True, help="URL of the index server")

    args = parser.parse_args()

    peer_thread = threading.Thread(target=start_peer, args=(args.peer_id, args.index_server_url))
    peer_thread.start()