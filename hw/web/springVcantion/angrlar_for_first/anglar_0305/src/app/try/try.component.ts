import { Component } from '@angular/core';
import { GenderPipe } from '../gender.pipe';

@Component({
  selector: 'app-try',
  templateUrl: './try.component.html',
  styleUrls: ['./try.component.scss']
})
export class TryComponent {

  toDate= new  Date();
  pi=3.14159;
  money=199;
  object={name:'Angular',version:'123'}
  userGender='m';//w 女 m男
  usermonth=2;
  getUserCenderText(){
    const res ='w';
    if(res=='w'){
      return " 淑女"
    }else if(res== 'm'){
      return "紳士"
      const genderPipe = new GenderPipe();
      //未完待續
    }
    return ""; // Add this line to return a value
  }




}
