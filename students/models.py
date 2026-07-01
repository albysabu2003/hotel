from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    
    # Subject marks (5 subjects)
    subject1 = models.CharField(max_length=50, default="Subject 1")
    subject1_marks = models.IntegerField(default=0)
    
    subject2 = models.CharField(max_length=50, default="Subject 2")
    subject2_marks = models.IntegerField(default=0)
    
    subject3 = models.CharField(max_length=50, default="Subject 3")
    subject3_marks = models.IntegerField(default=0)
    
    subject4 = models.CharField(max_length=50, default="Subject 4")
    subject4_marks = models.IntegerField(default=0)
    
    subject5 = models.CharField(max_length=50, default="Subject 5")
    subject5_marks = models.IntegerField(default=0)
    
    # Calculated fields
    total_marks = models.IntegerField(default=0)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    grade = models.CharField(max_length=10, default="")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.roll_number}"
    
    def calculate_grade(self):
        """Calculate total, percentage, and grade using Best-of-5 rule"""
        marks_list = [
            self.subject1_marks,
            self.subject2_marks,
            self.subject3_marks,
            self.subject4_marks,
            self.subject5_marks
        ]
        
        # Best of 5 - take top 5 scores (in case more subjects added later)
        best_marks = sorted(marks_list, reverse=True)[:5]
        
        # Calculate total and percentage
        self.total_marks = sum(best_marks)
        max_marks = 5 * 100  # 5 subjects x 100 marks each
        self.percentage = round((self.total_marks / max_marks) * 100, 2)
        
        # Determine grade based on percentage
        if self.percentage >= 90:
            self.grade = "A+"
        elif self.percentage >= 80:
            self.grade = "A"
        elif self.percentage >= 70:
            self.grade = "B+"
        elif self.percentage >= 60:
            self.grade = "B"
        elif self.percentage >= 50:
            self.grade = "C"
        elif self.percentage >= 40:
            self.grade = "D"
        else:
            self.grade = "F"
        
        return self.grade
    
    def save(self, *args, **kwargs):
        # Auto-calculate grade before saving
        self.calculate_grade()
        super().save(*args, **kwargs)
