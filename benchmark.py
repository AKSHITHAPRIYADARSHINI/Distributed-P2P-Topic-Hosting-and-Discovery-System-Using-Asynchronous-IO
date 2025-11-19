
import asyncio
import aiohttp
import time
import matplotlib.pyplot as plt

async def query_topic(index_server_url, topic, num_requests):
    async with aiohttp.ClientSession() as session:
        start_time = time.time()
        tasks = [session.get(f"{index_server_url}/query", params={'topic': topic}) for _ in range(num_requests)]
        await asyncio.gather(*tasks)
        end_time = time.time()
    return (end_time - start_time) / num_requests

async def main():
    index_server_url = 'http://127.0.0.1:5000'
    topic = 'example_topic'
    num_requests = 1000

    response_times = []
    for peers in [2, 4, 8]:
        tasks = [query_topic(index_server_url, topic, num_requests) for _ in range(peers)]
        avg_response_time = await asyncio.gather(*tasks)
        response_times.append(sum(avg_response_time) / len(avg_response_time))

    plt.plot([2, 4, 8], response_times)
    plt.xlabel('Number of Peers')
    plt.ylabel('Average Response Time (s)')
    plt.title('Average Response Time vs Number of Peers')
    plt.show()

if __name__ == '__main__':
    asyncio.run(main())

