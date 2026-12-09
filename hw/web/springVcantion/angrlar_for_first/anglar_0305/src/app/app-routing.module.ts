import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { DemoComponent } from './demo/demo.component';
import { TryComponent } from './try/try.component';
import { H1PikachuComponent } from './h1-pikachu/h1-pikachu.component';
import { MaterialPageComponent } from './material-page/material-page.component';
import { OutputDemoComponent } from './output-demo/output-demo.component';
import { Demo0708Component } from './demo0708/demo0708.component';
import { ChatComponent } from './chat/chat.component';

const routes: Routes = [
  {
    path:"demo",
    component:DemoComponent  
  },
  {
    path:"demo0708",
    component:Demo0708Component
  },{
    path:"try",
    component:TryComponent
  },{
    path:"h1Pikachu",
    component:H1PikachuComponent
  },{
    path:"materialPage",
    component:MaterialPageComponent
  },{
    path:"output-demo"
    ,component:OutputDemoComponent
  },{
    path:"chat",
    component:ChatComponent
  }

];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule {}
