package com.sharon.hw8_2;

import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.RadioButton;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    EditText etRateUSD, etRateCNY, etAmount;
    Button btnSaveRates, btnConvert;
    RadioButton rbToUSD, rbToCNY;
    TextView tvResult;
    SQLiteDatabase db;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        etRateUSD = findViewById(R.id.etRateUSD);
        etRateCNY = findViewById(R.id.etRateCNY);
        etAmount = findViewById(R.id.etAmount);
        btnSaveRates = findViewById(R.id.btnSaveRates);
        btnConvert = findViewById(R.id.btnConvert);
        rbToUSD = findViewById(R.id.rbToUSD);
        rbToCNY = findViewById(R.id.rbToCNY);
        tvResult = findViewById(R.id.tvResult);

        // 初始化SQLite數據庫
        db = openOrCreateDatabase("CurrencyDB", MODE_PRIVATE, null);
        db.execSQL("CREATE TABLE IF NOT EXISTS rates(currency VARCHAR PRIMARY KEY, rate DOUBLE);");

        btnSaveRates.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                saveRates();
            }
        });

        btnConvert.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                convertCurrency();
            }
        });

        loadRates();
    }

    private void saveRates() {
        double rateUSD = Double.parseDouble(etRateUSD.getText().toString());
        double rateCNY = Double.parseDouble(etRateCNY.getText().toString());

        db.execSQL("INSERT OR REPLACE INTO rates (currency, rate) VALUES ('USD', " + rateUSD + ");");
        db.execSQL("INSERT OR REPLACE INTO rates (currency, rate) VALUES ('CNY', " + rateCNY + ");");
    }

    private void loadRates() {
        Cursor cursor = db.rawQuery("SELECT * FROM rates", null);
        while (cursor.moveToNext()) {
            String currency = cursor.getString(0);
            double rate = cursor.getDouble(1);
            if (currency.equals("USD")) {
                etRateUSD.setText(String.valueOf(rate));
            } else if (currency.equals("CNY")) {
                etRateCNY.setText(String.valueOf(rate));
            }
        }
        cursor.close();
    }

    private void convertCurrency() {
        double amount = Double.parseDouble(etAmount.getText().toString());
        double rateUSD = getRate("USD");
        double rateCNY = getRate("CNY");

        double result;
        if (rbToUSD.isChecked()) {
            result = amount * rateUSD;
        } else {
            result = amount * rateCNY;
        }

        tvResult.setText("Result: " + result + " TWD");
    }

    private double getRate(String currency) {
        Cursor cursor = db.rawQuery("SELECT rate FROM rates WHERE currency = '" + currency + "'", null);
        if (cursor.moveToFirst()) {
            double rate = cursor.getDouble(0);
            cursor.close();
            return rate;
        }
        cursor.close();
        return 0;
    }
}

