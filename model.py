import djnag.db from django

class Employee(models.Model):
   __tablename__ = "Employee_tbl"
   name = models.charField(max_length=10)
   email = models.EmailField(unique=True)

   
   
