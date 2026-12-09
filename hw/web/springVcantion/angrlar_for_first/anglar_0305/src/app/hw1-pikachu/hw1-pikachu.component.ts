import { Component, EventEmitter, Input, Output } from '@angular/core';

@Component({
  selector: 'app-hw1-pikachu',
  templateUrl: './hw1-pikachu.component.html',
  styleUrls: ['./hw1-pikachu.component.scss']
})
export class Hw1PikachuComponent {

  @Input() imageUrls:any = "";
  @Input()genders :any =[];
  @Input() count :number=0;
  touched(){
    if(this.count%2==0){
      alert("皮卡啾～～～");
      console.log("皮卡啾～～～");
    }
    else
    {
      alert("喵～～～");
      console.log("喵～～～");
    }
  }
  @Input() arr: any=[];
  @Output() onSkilling = new EventEmitter();
  add1(){

  }
  add2(){

  }
  add3(){

  }
  add4(){

  }
  skilling(){
    this.onSkilling.emit();
  }
}
