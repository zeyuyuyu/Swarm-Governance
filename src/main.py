import os
import random
import time
from typing import List

class SwarmNode:
    def __init__(self, node_id: str):
        self.node_id = node_id
        self.neighbors = []
        self.proposals = []
        self.vote_counts = {}

    def add_neighbor(self, neighbor: 'SwarmNode'):
        self.neighbors.append(neighbor)

    def propose(self, proposal: str):
        self.proposals.append(proposal)

    def vote(self, proposal: str, vote: bool):
        if proposal in self.proposals:
            if vote:
                self.vote_counts[proposal] = self.vote_counts.get(proposal, 0) + 1
            else:
                self.vote_counts[proposal] = self.vote_counts.get(proposal, 0) - 1

class SwarmGovernance:
    def __init__(self, num_nodes: int):
        self.nodes = [SwarmNode(f'node_{i}') for i in range(num_nodes)]
        self.connect_nodes()

    def connect_nodes(self):
        for i in range(len(self.nodes)):
            for j in range(i+1, len(self.nodes)):
                if random.random() < 0.5:
                    self.nodes[i].add_neighbor(self.nodes[j])
                    self.nodes[j].add_neighbor(self.nodes[i])

    def propose_and_vote(self):
        for node in self.nodes:
            proposal = f'Proposal {len(node.proposals) + 1}'
            node.propose(proposal)
            for neighbor in node.neighbors:
                neighbor.vote(proposal, random.random() < 0.7)

    def get_accepted_proposals(self) -> List[str]:
        accepted_proposals = []
        for node in self.nodes:
            for proposal, vote_count in node.vote_counts.items():
                if vote_count > len(node.neighbors) // 2:
                    accepted_proposals.append(proposal)
        return accepted_proposals

def main():
    swarm = SwarmGovernance(10)
    for _ in range(10):
        swarm.propose_and_vote()
        accepted_proposals = swarm.get_accepted_proposals()
        print(f'Accepted proposals: {accepted_proposals}')
        time.sleep(1)

if __name__ == '__main__':
    main()