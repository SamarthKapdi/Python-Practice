class Node:
	def __init__(self, value):
		self.value = value
		self.next = None

class Linked_list:
	def __init__(self):
		self.head = None
		self.tail = None

	def insert(self, value):
		new_node = Node(value)
		if self.head is None:            # first node
			self.head = new_node
			self.tail = new_node
		else:
			self.tail.next = new_node    # attach at end
			self.tail = new_node

	def display(self):
		if self.head is None:
			print("empty")
		else:
			count = 0
			current = self.head
			while current is not None:
				print(current.value, end=" -> ")
				current = current.next
				count += 1
		print()
		print("size -->", count)
