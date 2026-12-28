# RPG CRUD Operations Prototype

This project contains a Python and CozoDB prototype for creating and modifying
Reified Property Graphs (RPGs). It supports the experimental work on
consistency-preserving CRUD operations for RPGs.

The prototype represents graph data and reified compositions as CozoDB
relations. The notebooks define and test operations for creating, updating, and
deleting reified nodes and reified edges. For each operation, we check its required
conditions, apply its changes, and check the structural validity of the
resulting RPG state.

## Project structure

```text
.
├── anaconda_projects/
├── example.db/
├── GraphCreation.ipynb
├── CreateReifiedNode.ipynb
├── CreateReifiedEdge.ipynb
├── updateOnReifiedNode.ipynb
├── updateOnReifiedEdge.ipynb
├── DeleteOnReifiedNodes.ipynb
└── DeleteOnReifiedEdges.ipynb