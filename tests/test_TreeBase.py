import pytest 
from src.tree_base import * 

def test_tree_init(): 
    myTree = TreeBase(5) 

    assert myTree.value == 5 

def test_tree_adds_int_child(): 
    myTree = TreeBase(10) 
    myTree.add_int_child(5) 

    assert len(myTree.children) > 0 
    assert myTree.children[0].node_parent == myTree 

def test_tree_adds_tree_child(): 
    myTree = TreeBase(100)
    childTree = TreeBase(10)  
    myTree.add_tree_child(childTree) 

    assert len(myTree.children) > 0 
    assert myTree.children[0].node_parent == myTree 

def test_tree_prevent_double_parent(): 
    myTree = TreeBase(10) 
    otherTree = TreeBase(20) 
    childTree = TreeBase(5) 

    myTree.add_tree_child(childTree)
    otherTree.add_tree_child(childTree) 

    assert childTree.node_parent == myTree 

def test_tree_get_parent(): 
    myTree = TreeBase(100) 
    myTree.add_int_child(50)

    assert myTree.children[0].node_parent == myTree  
