import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';

import { AppRoutingModule } from './app-routing.module';
import { AppComponent } from './app.component';
import { DemoComponent } from './demo/demo.component';
import { TryComponent } from './try/try.component';
import { GenderPipe } from './gender.pipe';
import { MonthPipe } from './month.pipe';
import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
import { HighlightDirective } from './highlight.directive';
import { MouseOverDirective } from './mouse-over.directive';
import { H1PikachuComponent } from './h1-pikachu/h1-pikachu.component';
import { FormsModule } from '@angular/forms';
import { MaterialPageComponent } from './material-page/material-page.component';
import { MatSlideToggleModule } from '@angular/material/slide-toggle';
import {MatButtonModule} from '@angular/material/button';
import { Hw1PikachuComponent } from './hw1-pikachu/hw1-pikachu.component';
import { OutputDemoComponent } from './output-demo/output-demo.component';
import { Demo0708Component } from './demo0708/demo0708.component';
import { HttpClientModule } from '@angular/common/http';
import { ReactiveFormsModule } from '@angular/forms';
import { ChatComponent } from './chat/chat.component';  

@NgModule({
  declarations: [
    AppComponent,
    DemoComponent,
    TryComponent,
    GenderPipe,
    MonthPipe,
    HighlightDirective,
    MouseOverDirective,
    H1PikachuComponent,
    MaterialPageComponent,
    Hw1PikachuComponent,
    OutputDemoComponent,
    Demo0708Component,
    ChatComponent
  ],
  imports: [
    BrowserModule,
    AppRoutingModule,
    BrowserAnimationsModule
    ,FormsModule
    ,MatSlideToggleModule,
    MatButtonModule,
    HttpClientModule,
    ReactiveFormsModule
  ],
  providers: [],
  bootstrap: [AppComponent]
})
export class AppModule { }
