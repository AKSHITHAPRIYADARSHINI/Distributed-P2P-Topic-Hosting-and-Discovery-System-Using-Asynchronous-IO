from flask import Flask, request, jsonify
import logging

app = Flask(__name__)
index = {}
logging.basicConfig(level=logging.INFO)

@app.route('/register', methods=['POST'])
def register_topic():
    data = request.json
    peer_id = data['peer_id']
    topic = data['topic']
    
    if topic in index and peer_id not in index[topic]:
        return "Topic already registered by another peer", 409
    
    if topic not in index:
        index[topic] = []
    
    if peer_id not in index[topic]:
        index[topic].append(peer_id)
    
    logging.info(f"Registered topic: {topic} by peer: {peer_id}")
    return "Topic registered", 200

@app.route('/unregister', methods=['POST'])
def unregister_topic():
    data = request.json
    peer_id = data['peer_id']
    topic = data['topic']
    
    if topic in index and peer_id in index[topic]:
        index[topic].remove(peer_id)
    
    logging.info(f"Unregistered topic: {topic} by peer: {peer_id}")
    return "Topic unregistered", 200

@app.route('/query', methods=['GET'])
def query_topic():
    topic = request.args.get('topic')
    peers = index.get(topic, [])
    logging.info(f"Query for topic: {topic}")
    return jsonify(peers)

@app.route('/list', methods=['GET'])
def list_topics():
    topics_peers = {topic: ', '.join(peers) for topic, peers in index.items()}
    logging.info(f"Listing topics and peers: {topics_peers}")
    return jsonify(index)

if __name__ == '__main__':
    app.run(debug=True)