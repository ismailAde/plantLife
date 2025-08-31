class PlantLife:
	#The class desines every attribute and method of any plant life 
	#particularly in game form

	def __init__(self, name_of_plant='noname'):
		self.name = name_of_plant
		self.status = {'age':0, 'health':'healthy'}
		self.leaf = {}
		self.stem = {}
		self.fruit = {}


		self.plant_development()

	def plant_development(self):

		if self.plant_seed():
			self.plant_germination()


	def plant_seed(self):
		question = "Enter End to Exit Test\n=>You have a seed, what would you like to do with it? :\n"
		good_response = "Great choice to grow a seed!"
		bad_response = "Not such a good idea if you want to grow a seed. Try Again!"
		right_answers = ['plant']

		seed_requirements = self.farmer_QA(question, good_response, bad_response, right_answers)
		if seed_requirements:
			return True
		else :
			return False


	def plant_germination(self, *water_required):
		question = "What would you give your planted seed to help it germinate? "
		good_response = "Great choice to germination!"
		bad_response = "Not good enough if you want your seed to Germinate. Try Again!"
		right_answers = ['water', 'heat']
		
		germination_req = self.farmer_QA(question, good_response, bad_response, right_answers)
		if germination_req :
			print("You've provided everything your seed needs to germinate...")
			print("call sprout function to sprout or increase stem and leaves")

	def plant_sprout(self):
		#Sprout method fetches current plant status and increases number of leaves 
		#Or in cases of poorly managed plant, color of leaf
		#health precedes growth
		#Then Growth is the measure of of plant progress
		plant_leaf_count = self.leaf.get('number', 1)
		plant_leaf_color = self.leaf.get('color', 'green')
		plant_stem = self.leaf.get('number', 1)
		plant_status = self.leaf.get('number', 1)


	def farmer_QA(self, fm_question, fm_good_response, fm_bad_response, fm_right_answers):
		#Farmer_QA takes a question as input and asks continuously
		#Until 
		while True:
			farmer_input = input(fm_question).split()
			#End game instantly if input coniatnt end in any case
			if ('end'.title() in farmer_input) or ('end'.upper() in farmer_input) or ('end' in farmer_input) :
				print("Game Ended!")
				return None

			else:
				#Validate input against sample answers and return correct 
				#answers as a list of answers if present in the input
				for right_answer in fm_right_answers :
					#print(f"step1: {right_answer}\n")
					if right_answer in farmer_input :
						fm_right_answers.remove(right_answer)

				if fm_right_answers == []:
					return True
				else: 
					print(fm_bad_response)
					continue 




#Instantiating the defined plantlife class
#Create a plant named Cara
cara = PlantLife()
