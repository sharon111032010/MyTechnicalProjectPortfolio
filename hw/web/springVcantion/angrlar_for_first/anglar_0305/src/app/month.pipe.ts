import { Pipe, PipeTransform } from '@angular/core';

@Pipe({
  name: 'month'
})
export class MonthPipe implements PipeTransform {

  transform(value: unknown, ...args: unknown[]): unknown {
    switch(value){
      case 1:
        return "一月"
      case 2:
        return "二月"
      case 3:
        return "三月"
      case 4:
        return "四月"
      case 5:
        return "五月"
      case 6:
        return "六月"
    }
    return null;
  }

}
