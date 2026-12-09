package com.sharon.hw8_1;

import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    EditText etStudentId, etName, etScore;
    Button btnAdd, btnUpdate, btnDelete, btnDisplay;
    TextView tvResults;
    SQLiteDatabase db;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        etStudentId = findViewById(R.id.etStudentId);
        etName = findViewById(R.id.etName);
        etScore = findViewById(R.id.etScore);
        btnAdd = findViewById(R.id.btnAdd);
        btnUpdate = findViewById(R.id.btnUpdate);
        btnDelete = findViewById(R.id.btnDelete);
        btnDisplay = findViewById(R.id.btnDisplay);
        tvResults = findViewById(R.id.tvResults);

        // 初始化SQLite數據庫
        db = openOrCreateDatabase("StudentDB", MODE_PRIVATE, null);
        db.execSQL("CREATE TABLE IF NOT EXISTS students(id VARCHAR PRIMARY KEY, name VARCHAR, score INT);");

        btnAdd.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                addStudent();
            }
        });

        btnUpdate.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                updateStudent();
            }
        });

        btnDelete.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                deleteStudent();
            }
        });

        btnDisplay.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                displayStudents();
            }
        });
    }

    private void addStudent() {
        String id = etStudentId.getText().toString();
        String name = etName.getText().toString();
        int score = Integer.parseInt(etScore.getText().toString());

        db.execSQL("INSERT INTO students VALUES('" + id + "', '" + name + "', " + score + ");");
        clearFields();
    }

    private void updateStudent() {
        String id = etStudentId.getText().toString();
        int score = Integer.parseInt(etScore.getText().toString());

        db.execSQL("UPDATE students SET score=" + score + " WHERE id='" + id + "';");
        clearFields();
    }

    private void deleteStudent() {
        String id = etStudentId.getText().toString();

        db.execSQL("DELETE FROM students WHERE id='" + id + "';");
        clearFields();
    }

    private void displayStudents() {
        Cursor cursor = db.rawQuery("SELECT * FROM students", null);
        if (cursor.getCount() == 0) {
            tvResults.setText("No records found.");
            return;
        }

        StringBuilder results = new StringBuilder();
        while (cursor.moveToNext()) {
            String id = cursor.getString(0);
            String name = cursor.getString(1);
            int score = cursor.getInt(2);
            results.append("ID: ").append(id).append(", Name: ").append(name).append(", Score: ").append(score).append("\n");
        }

        tvResults.setText(results.toString());
        cursor.close();
    }

    private void clearFields() {
        etStudentId.setText("");
        etName.setText("");
        etScore.setText("");
    }
}

