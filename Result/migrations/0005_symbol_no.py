from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('Result', '0004_subjectmark_practical_marks_subjectmark_theory_marks_and_more'),
    ]

    operations = [
        migrations.RenameField(
            model_name='studentresult',
            old_name='roll_no',
            new_name='symbol_no',
        ),
        migrations.AlterField(
            model_name='studentresult',
            name='symbol_no',
            field=models.CharField(
                max_length=10,
                help_text='Symbol number, up to 10 characters, letters and digits allowed (e.g. 1234567890 or ABC0012345).',
            ),
        ),
        migrations.AlterModelOptions(
            name='studentresult',
            options={'ordering': ['student_class', 'faculty', 'symbol_no']},
        ),
        migrations.AlterUniqueTogether(
            name='studentresult',
            unique_together={('academic_year', 'exam_name', 'student_class', 'faculty', 'symbol_no')},
        ),
    ]
