import { Component } from '@angular/core';

@Component({
  selector: 'app-output-demo',
  templateUrl: './output-demo.component.html',
  styleUrls: ['./output-demo.component.scss']
})
export class OutputDemoComponent {
  imgSrc ="";
  // https://fakeimg.pl/350x200/?text=Hello

  count =0;
  fun1(){
    this.count+=100;
    this.imgSrc="https://fakeimg.pl/350x200/?text=1招"
  }
  fun2(){
    this.count+=200;
    this.imgSrc="https://fakeimg.pl/350x200/?text=2招"
  }
  fun3(){
    this.count+=300;
    this.imgSrc="https://fakeimg.pl/350x200/?text=3招"
  }
  fun4(){
    this.count+=400;
    this.imgSrc="https://fakeimg.pl/350x200/?text=4招"
  }
}
