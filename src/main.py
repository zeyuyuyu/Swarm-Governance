import os
import json
import hashlib
import time

class SwarmGovernance:
    def __init__(self):
        self.nodes = []
        self.proposals = []
        self.votes = {}

    def add_node(self, node_id, public_key):
        self.nodes.append({
            'id': node_id,
            'public_key': public_key,
            'balance': 0
        })

    def submit_proposal(self, proposer_id, proposal_data):
        proposal = {
            'id': hashlib.sha256(f'{proposer_id}:{time.time()}'.encode()).hexdigest(),
            'proposer_id': proposer_id,
            'data': proposal_data,
            'timestamp': time.time(),
            'votes': 0
        }
        self.proposals.append(proposal)
        return proposal['id']

    def vote_on_proposal(self, voter_id, proposal_id, vote):
        if proposal_id not in self.votes:
            self.votes[proposal_id] = {}
        self.votes[proposal_id][voter_id] = vote
        proposal = next(p for p in self.proposals if p['id'] == proposal_id)
        proposal['votes'] += 1 if vote else -1

    def execute_proposal(self, proposal_id):
        proposal = next(p for p in self.proposals if p['id'] == proposal_id)
        if proposal['votes'] > len(self.nodes) // 2:
            # Execute proposal logic here
            print(f'Executing proposal: {proposal_data}')
        else:
            print(f'Proposal {proposal_id} did not reach majority vote.')
