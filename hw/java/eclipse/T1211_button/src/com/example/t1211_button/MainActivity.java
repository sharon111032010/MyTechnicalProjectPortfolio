package com.example.t1211_button;

import android.app.Activity;
import android.graphics.Color;
import android.os.Bundle;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import android.view.View.OnClickListener;
import android.widget.Button;
import android.widget.TextView;


public class MainActivity extends Activity {
	TextView tv1;
	Button btn1,btn2,btn3,btn4;
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        tv1=(TextView)findViewById(R.id.textView1);
        btn1=(Button)findViewById(R.id.button1);
        btn2=(Button)findViewById(R.id.button2);
        btn3=(Button)findViewById(R.id.button3);
        btn4=(Button)findViewById(R.id.button4);
        OnClickListener OCL= new OnClickListener(){
			@Override
			public void onClick(View v) {
				// TODO Auto-generated method stub
				int id = ((Button)v).getId();
				switch (id) {
				case R.id.button1:
					tv1.setText(((Button)v).getText());
			    	tv1.setTextColor(Color.RED);
			    	tv1.setTextSize(16);
			    	btn1.setBackgroundColor(Color.RED);
					break;
				case R.id.button2:
					tv1.setText(((Button)v).getText());
			    	tv1.setTextColor(Color.BLUE);
			    	tv1.setTextSize(26);
			    	btn2.setBackgroundColor(Color.BLUE);
					break;
				case R.id.button3:
					// TODO Auto-generated method stub
					tv1.setText(((Button)v).getText());
			    	tv1.setTextColor(Color.GREEN);
			    	tv1.setTextSize(36);
			    	btn3.setBackgroundColor(Color.GREEN);
					break;
				case R.id.button4:
					tv1.setText(((Button)v).getText());
			    	tv1.setTextColor(Color.YELLOW);
			    	tv1.setTextSize(20);
			    	//btn4.setBackgroundColor(Color.YELLOW);
			    	finish();
	
				}
			}};
			btn1.setOnClickListener(OCL);
			btn2.setOnClickListener(OCL);
			btn3.setOnClickListener(OCL);
			btn4.setOnClickListener(OCL);
			
        }
        	
        
        /*
        btn1.setOnClickListener(new OnClickListener(){
        
			@Override
			public void onClick(View v) {
				tv1.setText(((Button)v).getText());
		    	tv1.setTextColor(Color.RED);
		    	tv1.setTextSize(16);
		    	btn1.setBackgroundColor(Color.RED);
				
			}});
        btn2.setOnClickListener(new OnClickListener(){

			@Override
			public void onClick(View v) {
				// TODO Auto-generated method stub
				tv1.setText(((Button)v).getText());
		    	tv1.setTextColor(Color.BLUE);
		    	tv1.setTextSize(26);
		    	btn2.setBackgroundColor(Color.BLUE);
			}});
        btn3.setOnClickListener(new OnClickListener(){

			@Override
			public void onClick(View v) {
				// TODO Auto-generated method stub
				tv1.setText(((Button)v).getText());
		    	tv1.setTextColor(Color.GREEN);
		    	tv1.setTextSize(36);
		    	btn3.setBackgroundColor(Color.GREEN);
			}});
        btn4.setOnClickListener(new OnClickListener(){

			@Override
			public void onClick(View v) {
				// TODO Auto-generated method stub
				tv1.setText(((Button)v).getText());
		    	tv1.setTextColor(Color.YELLOW);
		    	tv1.setTextSize(20);
		    	//btn4.setBackgroundColor(Color.YELLOW);
		    	finish();
			}});
    }
    */
    /*
    public void btn1_Click(View v ){
    	tv1.setText(((Button)v).getText());
    	tv1.setTextColor(Color.RED);
    	tv1.setTextSize(16);
    	btn1.setBackgroundColor(Color.RED);
    	
	
    }
    public void btn2_Click(View v ){
    	tv1.setText(((Button)v).getText());
    	tv1.setTextColor(Color.BLUE);
    	tv1.setTextSize(26);
    	btn2.setBackgroundColor(Color.BLUE);
	
    }
    public void btn3_Click(View v ){
    	tv1.setText(((Button)v).getText());
    	tv1.setTextColor(Color.GREEN);
    	tv1.setTextSize(36);
    	btn3.setBackgroundColor(Color.GREEN);
    }
    public void btn4_Click(View v ){
    	tv1.setText(((Button)v).getText());
    	tv1.setTextColor(Color.YELLOW);
    	tv1.setTextSize(20);
    	//btn4.setBackgroundColor(Color.YELLOW);
    	finish();
    }
    */
  
}
