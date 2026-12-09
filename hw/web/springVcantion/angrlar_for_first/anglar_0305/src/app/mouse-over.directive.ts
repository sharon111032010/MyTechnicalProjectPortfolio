import { Directive, ElementRef, HostListener } from '@angular/core';

@Directive({
  selector: '[appMouseOver]'
})
export class MouseOverDirective {
//一種裝飾器，可以用來監聽元素的事件，當事件觸發時，執行指定的方法
  @HostListener('mouseenter') onMouseEnter() {
    this.highlight('yellow', '#948520');
  }
  @HostListener('mouseleave') onMouseLeave() {
    this.highlight('', '#fff111');
  }
  constructor(
   private el: ElementRef
  ) {
  }

  private highlight(backgroundColor: string, color: string) {
    this.el.nativeElement.style.backgroundColor = backgroundColor;
    this.el.nativeElement.style.color = color;
  }
}
