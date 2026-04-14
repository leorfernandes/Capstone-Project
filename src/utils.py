class LoadData:
    def load_data(file_path):
        """
        Parses the network.txt file and returns nodes, edges, and packages.
        """
        nodes = []
        edges = []
        packages = []
        
        current_section = None
        

        with open(file_path, 'r') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                
                # Check for section headers
                if line == "NODES":
                    current_section = "NODES"
                    continue
                elif line == "EDGES":
                    current_section = "EDGES"
                    continue
                elif line == "PACKAGES":
                    current_section = "PACKAGES"
                    continue
                
                if current_section == "NODES":
                    nodes.extend(line.split())
                
                elif current_section == "EDGES":
                    parts = line.split()
                    u, v, w = parts[0], parts[1], int(parts[2])
                    edges.append((u, v, w))
                
                elif current_section == "PACKAGES":
                    parts = line.split()
                    pkg_id = parts[0]
                    priority = int(parts[1])
                    dest = parts[2]
                    weight = float(parts[3])
                    packages.append({
                        "id": pkg_id, 
                        "priority": priority, 
                        "dest": dest, 
                        "weight": weight
                        })
                                  
        return nodes, edges, packages