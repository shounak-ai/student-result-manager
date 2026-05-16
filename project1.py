f = open("student.txt", "a")

class add_student():
	def __init__(self, name, grade, roll, phy_ma, che_ma, bio_ma, math_ma, hmath_ma):
		self.name = name 
		self.grade = grade
		self.roll = roll
		self.phy_ma = phy_ma
		self.che_ma = che_ma
		self.bio_ma = bio_ma
		self.math_ma = math_ma
		self.hmath_ma = hmath_ma
		
	def calc_totalAvgPerGra(self) :
		total = (self.phy_ma + self.che_ma + self.bio_ma + self.math_ma + self.hmath_ma)
		print("Total : " + str(total))
		f.write("Total : " + str(total) + "\n")
		average = total/5
		percentage = (total/500)*100
		print("Average : " + str(average))
		print("Percentage : " + str(percentage))
		f.write("Average : " + str(average) + "\n")
		f.write("Percentage : " + str(percentage) + "\n")
		
		gr = None
		if total >= 400:
			gr = "A+"
		elif total >= 350:
			gr = "A"
		elif total >= 300:
			gr = "B"
		elif total >= 250:
			gr = "C"
		elif total >= 200:
			gr = "F"
		else :
			gr = "None"
		print("Grade : " + gr)
		f.write("Grade : " + gr + "\n")	
n = int(input("How many students result you want to create : "))
i = 1

while i <= n:
	i += 1
	
	na = input("Enter student's name : ")
	gr = input("Enter student's grade : ")
	ro = input("Enter student's roll : ")
	pm = int(input("Enter student's physics mark : "))
	cm = int(input("Enter student's chemistry mark : "))
	bm = int(input("Enter student's biology mark : "))
	mm = int(input("Enter student's math mark : "))
	hmm = int(input("Enter student's higher math mark : "))
	
	st = add_student(na, gr, ro, pm, cm, bm, mm, hmm)
	
	nam = st.name
	gra = st.grade
	rol = st.roll
	phm = st.phy_ma
	chm = st.che_ma
	bhm = st.bio_ma
	mtm = st.math_ma
	hmtm = st.hmath_ma
	
	
	f.write("Name : " + nam + "\n")
	f.write("Grade : " + gra + "\n")
	f.write("Roll : " + rol + "\n")
	
	f.write("Physics : " + str(phm) + "\n")
	f.write("Chemistry : " + str(chm) + "\n")
	f.write("Biology : " + str(bhm) + "\n")
	f.write("Math : " + str(mtm) + "\n")
	f.write("Higher Math : " + str(hmtm) + "\n")
	st.calc_totalAvgPerGra()
	
	f.write("------------------\n")

f.close()