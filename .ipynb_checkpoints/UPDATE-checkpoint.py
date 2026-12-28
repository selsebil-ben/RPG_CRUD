from pycozo.client import Client


client = Client('rocksdb', 'example.db')

# relationn creation 
res = client.run("""
{:create node {id_n: Int}} 
{:create edge {id_e: Int=>ns: Int,nd: Int}}
 {:create label {ln: String}} 
 {:create prop {key: String}} 
 {:create node_label {id_n: Int, ln: String}} 
 {:create edge_label {id_e: Int, ln: String}} 
 {:create node_prop {id_n: Int,key: String=>value: String}} 
 {:create edge_prop {id_e: Int,key: String=>value: String}}
 """)
print(res)

#health check of rel creation
res = client.run('::relations')
print(res)