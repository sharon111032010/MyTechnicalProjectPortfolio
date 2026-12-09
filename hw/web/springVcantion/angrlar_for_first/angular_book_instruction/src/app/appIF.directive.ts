import { Directive,Input,TemplateRef,ViewContainerRef } from "@angular/core";

@Directive({selector:'[appIF]'})

export class AppIFDirective{

    constructor(
        private templateRef:TemplateRef<any>,
        private viewContainer :ViewContainerRef   
        ){ }
    
    @Input() set appIf(condition:boolean){
        if(condition){
            this.viewContainer.createEmbeddedView(this.templateRef);           
        }else if(!condition){
            this.viewContainer.clear();
        }
    }
}