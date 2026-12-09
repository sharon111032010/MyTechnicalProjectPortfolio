import { Pipe, PipeTransform } from '@angular/core';

@Pipe({
  name: 'gender'
})
export class GenderPipe implements PipeTransform {
  // PipeTransform->interface

  transform(value: unknown, ): unknown {
  // ...args: unknown[] -> inupt number string...
    switch(value){
      case 'W':
        return '女生'
      case 'M':
        return '男生'
      default:
        return '未知'
    }
    return null;
  }

}
