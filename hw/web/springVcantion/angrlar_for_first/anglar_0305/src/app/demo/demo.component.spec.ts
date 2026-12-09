import { ComponentFixture, TestBed } from '@angular/core/testing';

import { DemoComponent } from './demo.component';

describe('DemoComponent', () => {
  let component: DemoComponent;
  let fixture: ComponentFixture<DemoComponent>;

  beforeEach(() => {
    TestBed.configureTestingModule({
      declarations: [DemoComponent]
    });
    fixture = TestBed.createComponent(DemoComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});

fdescribe('0311class',()=>{
  // it("text",()=>{
  //   expect("a").toBe("a")
  // })
  // it("toBeclose",()=>{
  //   expect(21.187).toBeGreaterThan(25);
  // })
  it("test true",()=>{
    expect(true).toBeTrue();
  })

  it("text true or false",()=>{
    const n =null;
    expect(n).toBeNull();
  })

  it ("text true or false ",()=>{
    // expect("text string ").toMatch(/sring$/);
    //會報錯
  })

  it("text devide function",()=>{
    expect(function(){devide(10,0)}).toThrowError(Error,'b不能為0');
  })
})

function devide(a:number,b:number){
  if(b===0){
    throw new Error("b不能為0");
  }
  return a/b;
}
