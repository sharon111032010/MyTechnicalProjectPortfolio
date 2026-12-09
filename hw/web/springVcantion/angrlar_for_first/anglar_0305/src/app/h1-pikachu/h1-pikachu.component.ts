import { Component } from '@angular/core';

@Component({
  selector: 'app-h1-pikachu',
  templateUrl: './h1-pikachu.component.html',
  styleUrls: ['./h1-pikachu.component.scss']
})
export class H1PikachuComponent {
[x: string]: any;
  name="Pikachu";
  catImgSrc="https://t4.ftcdn.net/jpg/00/97/58/97/360_F_97589769_t45CqXyzjz0KXwoBZT9PRaWGHRk5hQqQ.jpg";
  pikachuImgSrc="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQhAdxQy5uOUAL0yldhcA8g6SgpNB40sNavyQ&usqp=CAU";
  rand = Math.random() < 0.5 ? '公' : '母';
  genders :string[]= [this.rand];
  imageUrls: string[] = [this.rand=='公'?this.catImgSrc:this.pikachuImgSrc];
  // genders: string[] = [];
  tempImg:string[] = [];
  tempGeeders:string[] = [];
  count:number =0;
  hideIschecked:boolean = false; // false=>show, true=>hide
  skillRecordList:string[] = [];
  more() {
    // const randomGender = Math.random() < 0.5 ? '公' : '母';
    // this.genders.push(randomGender);
    if(this.hideIschecked==true){
      // true => hide don't show
    }else{
      const randomGender = Math.random() < 0.5 ? '公' : '母';
      this.genders.push(randomGender);
      if(randomGender=="公"){
      this.imageUrls.push(this.catImgSrc);
      }else{
        this.imageUrls.push(this.pikachuImgSrc);
      }
      this.count+=1;
    }
  }
  hide() {
    if(this.hideIschecked){
      this.hideIschecked=false;
      this.imageUrls=this.tempImg;
      this.genders=this.tempGeeders;
    } else {
      this.tempImg=this.imageUrls;
      this.tempGeeders=this.genders;
      this.imageUrls = [];
      this.genders = [];
      this.hideIschecked=true;
    }   
  }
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
  arr:string[]=["招1","招2","招3","招4"]
  addSkillRecord(){
    this.skillRecordList.push("test")
  }
}
