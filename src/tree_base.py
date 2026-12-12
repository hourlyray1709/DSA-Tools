from __future__ import annotations

class TreeBase: 
    def __init__(self, value=0) -> None:
        """
        Creates a new tree 

        @param value (default 0): the label or value represented by this node
        """

        self.value = value
        self.children = [] 
        self.node_parent = None 

    def root(self) -> TreeBase: 
        """
        Returns the root of the tree 
        """
        parent = self.get_parent() 

        while parent != None: 
            temp = parent.get_parent() 

            if temp != None: 
                parent = temp 
            else: 
                break 

        if parent == None: 
            return self 
        else: 
            return parent 

    def add_tree_child(self, child: TreeBase) -> None: 
        """
        Adds a child to the current node 
        This function adds a tree as a child 

        @param child: The child we are adding
        """

        if child.node_parent == None: 
            self.children.append(child) 
            child.node_parent = self 

    def add_int_child(self, child: int) -> None: 
        """
        Adds a child to the current node 
        This function adds a leaf node 

        @param child: The integer number that labels the child
        """

        child_node = TreeBase(child)
        self.children.append(child_node) 
        child_node.node_parent = self  

    def get_parent(self) -> TreeBase | None: 
        """
        Returns the parent of this node
        """
        return self.node_parent

    def get_children(self) -> list[TreeBase]:
        """
        Returns the children of this node 
        """

        return self.children  





if __name__ == "__main__": 
    pass 