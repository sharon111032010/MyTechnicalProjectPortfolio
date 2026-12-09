//一個介面 
interface Ia1 {
    performanceSelect : string,
    publishDate : string,
    performanceDate : string[],
  }
  //一個擁有id的介面 並且繼承了 Ia1的資料型態
  interface Ia2 extends Ia1{
    id:number;
  }
  //兩層的介面 
  interface Iout{
    activity:Ia1[];
  }
  //兩層的介面 並且裡面是Ia2的陣列型態
  interface Iout2{
    activity:Ia2[];
  }
  const pushData_3:Ia1={performanceSelect: "舞蹈",
      publishDate: "2024/11/05 09:27 上午",
      performanceDate: ["2024/02/23 09:00 上午~2024/02/23 05:00 下午", "2024/02/24 09:00 上午~2024/02/24 05:00 下午", "2024/02/25 09:00 上午~2024/02/25 05:00 下午", "2024/02/26 09:00 上午~2024/02/26 05:00 下午", "2024/02/27 09:00 上午~2024/02/27 05:00 下午", "2024/02/28 09:00 上午~2024/02/28 05:00 下午", "2024/02/29 09:00 上午~2024/02/29 05:00 下午", "2024/03/01 09:00 上午~2024/03/01 05:00 下午", "2024/03/02 09:00 上午~2024/03/02 05:00 下午", "2024/03/03 09:00 上午~2024/03/03 05:00 下午", "2024/11/04 09:00 上午~2024/03/04 05:00 下午", "2024/03/05 09:00 上午~2024/03/05 05:00 下午", "2024/03/06 09:00 上午~2024/03/06 05:00 下午", "2024/03/07 09:00 上午~2024/03/07 05:00 下午", "2024/03/08 09:00 上午~2024/03/08 05:00 下午", "2024/03/09 09:00 上午~2024/03/09 05:00 下午", "2024/03/10 09:00 上午~2024/03/10 05:00 下午"],
      }
  const temp_3:Ia1[]=[{
    performanceSelect: "舞蹈",
    publishDate: "2024/01/05 09:27 上午",
    performanceDate: ["2024/12/15 09:00 上午~2024/12/15 05:00 下午", "2024/02/15 09:00 上午~2024/02/15 05:00 下午", "2024/11/25 09:00 上午~2024/02/25 05:00 下午", "2024/02/26 09:00 上午~2024/02/26 05:00 下午", "2024/11/27 09:00 上午~2024/02/27 05:00 下午", "2024/02/28 09:00 上午~2024/02/28 05:00 下午", "2024/02/29 09:00 上午~2024/02/29 05:00 下午", "2024/03/01 09:00 上午~2024/03/01 05:00 下午", "2024/03/02 09:00 上午~2024/03/02 05:00 下午", "2024/03/03 09:00 上午~2024/03/03 05:00 下午", "2024/03/04 09:00 上午~2024/03/04 05:00 下午", "2024/03/05 09:00 上午~2024/03/05 05:00 下午", "2024/03/06 09:00 上午~2024/03/06 05:00 下午", "2024/03/07 09:00 上午~2024/03/07 05:00 下午", "2024/03/08 09:00 上午~2024/03/08 05:00 下午", "2024/03/09 09:00 上午~2024/03/09 05:00 下午", "2024/03/10 09:00 上午~2024/03/10 05:00 下午"],
  },
    {
      performanceSelect: "音樂",
      publishDate: "2024/11/05 09:27 上午",
      performanceDate: ["2024/12/15 09:00 上午~2024/12/15 05:00 下午", "2024/02/24 09:00 上午~2024/02/24 05:00 下午", "2024/02/25 09:00 上午~2024/02/25 05:00 下午", "2024/02/26 09:00 上午~2024/02/26 05:00 下午", "2024/02/27 09:00 上午~2024/02/27 05:00 下午", "2024/02/28 09:00 上午~2024/02/28 05:00 下午", "2024/02/29 09:00 上午~2024/02/29 05:00 下午", "2024/03/01 09:00 上午~2024/03/01 05:00 下午", "2024/11/02 09:00 上午~2024/03/02 05:00 下午", "2024/03/03 09:00 上午~2024/03/03 05:00 下午", "2024/03/04 09:00 上午~2024/03/04 05:00 下午", "2024/03/05 09:00 上午~2024/03/05 05:00 下午", "2024/03/06 09:00 上午~2024/03/06 05:00 下午", "2024/03/07 09:00 上午~2024/03/07 05:00 下午", "2024/03/08 09:00 上午~2024/03/08 05:00 下午", "2024/03/09 09:00 上午~2024/03/09 05:00 下午", "2024/03/10 09:00 上午~2024/03/10 05:00 下午"],
  
      }, 
    {performanceSelect: "舞蹈",
      publishDate: "2024/12/15 09:27 上午",
      performanceDate: ["2024/02/23 09:00 上午~2024/02/23 05:00 下午", "2024/02/24 09:00 上午~2024/02/24 05:00 下午", "2024/02/25 09:00 上午~2024/02/25 05:00 下午", "2024/02/26 09:00 上午~2024/02/26 05:00 下午", "2024/02/27 09:00 上午~2024/02/27 05:00 下午", "2024/02/28 09:00 上午~2024/02/28 05:00 下午", "2024/02/29 09:00 上午~2024/02/29 05:00 下午", "2024/03/01 09:00 上午~2024/03/01 05:00 下午", "2024/03/02 09:00 上午~2024/03/02 05:00 下午", "2024/03/03 09:00 上午~2024/03/03 05:00 下午", "2024/11/04 09:00 上午~2024/03/04 05:00 下午", "2024/03/05 09:00 上午~2024/03/05 05:00 下午", "2024/03/06 09:00 上午~2024/03/06 05:00 下午", "2024/03/07 09:00 上午~2024/03/07 05:00 下午", "2024/03/08 09:00 上午~2024/03/08 05:00 下午", "2024/03/09 09:00 上午~2024/03/09 05:00 下午", "2024/03/10 09:00 上午~2024/03/10 05:00 下午"],
      }
  ]
  const outdata_3 :Iout={
    activity: temp
  }
  /*
  let temp2:Ia2[]=new Array(temp.length);
  // for (let i = 0 ; i<temp.length;i++){
  //   temp2[i].id=i;
  // }
  temp2[0].id=5;
  console.log(temp2);
  */
  // use some 有點像or 
  const Q3_1=temp.some(element=>element.performanceSelect=="舞蹈");
  //console.log(Q3_1);
  // use every 有點像 and
  const Q3_2=temp.every(element=>element.performanceSelect=="舞蹈");
  //console.log(Q3_2);
  // use include 
  //!!!!
  const Q4_err = temp.some((res)=>{res.publishDate.includes("12/15")});// 若有{}要加return
  const Q4_1 = temp.some((res) => res.publishDate.includes("12/15"));
  //console.log(Q4);
  
  const Q5 = temp.some((res) => {
    return res.performanceDate.some((dateRange) => {
      return dateRange.includes("12/15");
    });
  });
  
  console.log(Q5); 
  
  
  
  
  const Q4_2 = temp.some((res) => {
    // 使用 includes 檢查 publishDate 中是否包含 "12/15"
    return res.publishDate.includes("12/15");
  });
  
  console.log(Q4);
  
  /*
  const temp2: Ia2[] = [];
  
  function callArr(a1: Ia1[]): Ia2[] {
    for (let i = 0; i < a1.length; i++) {
      const tempIa2: Ia2 = call(a1[i], i);
      temp2.push(tempIa2);
    }
    return temp2;
  }
  
  function call(a1: Ia1, idNum: number): Ia2 {
    const t1: Ia2 = {
      id: idNum,  // 加上對應的 id
      performanceDate: a1.performanceDate,
      performanceSelect: a1.performanceSelect,
      publishDate: a1.publishDate,
    };
    return t1;
  }
  */
  //callArr(temp);  // 呼叫函數來修改 temp2 的值
  //console.log(temp2);
  
  const temp2:Ia2[]=[];
  function callArr(a1:Ia1[]):Ia2[]{
    let t2:Ia2[];
    for (let i =0 ;i<temp.length;i++){
      console.log(call(a1[i],i));
      temp2.push(call(a1[i],i));
    }
    return temp2;
  }
  function call (a1:Ia1,idNum:number):Ia2{
    const t1:Ia2={
      id: 0,
      performanceSelect: "",
      publishDate: "",
      performanceDate: []
    };
    t1.id=idNum;
    t1.performanceDate=a1.performanceDate;
    t1.performanceSelect=a1.performanceSelect;
    t1.publishDate=a1.publishDate;
    console.log(t1);
    return t1;
  }
  //callArr(temp);
  //console.log(temp2);
  


/**
 * https://www.typescriptlang.org/zh/play?#code/PTQAcpoBUablCN0gCAoAlgOwC4FMBOAzAhgY3VgElcBGWAb3llgActsB7TAW12UIGV0AbdfKlgAuWAGdUmFAHMANDXoBXAEa9EYgBYARXBhHjJM+bQY4W7Tuh17REqcmkBtALryAvvBARAgyaBIc0QAJoAhbjCwgGRygChygD5+gP5GgGFyJORBgOMxgJmmgNHqgNKGSGiMBESkAEyw6AAeGMgBYolk1LSBwsiKrMpYANzwHiCAloqAJjohcDkYOPkkTIqodbAEqIgAboioAJ7CpGQuHV3AfQPhEYCHEdCA9GZFQYDGaYDoSllDeYRjE4VTM-OLK0UbnfD4TMgSSprWXCrcgAXkopmYbA43D4AlQogARIA8IMAEnEI4y0JSqdTaXToRGFAAMhQALMAyGRgISAKywQkATmEhQA7LBAFBygAlldEKEyMczQqx40SOBFE0lUwrAQoAZjpjMJhPZHIAfmKycSpbKacIFbBANByXNksFFxPVktJcp1is5qtNEqlJLp1Kt+sNxrV9sKtIZLptHo1XqdLoN6PddoDADZLbq-eHzVHtbqQ0aTeKA6yfTGVf7zRnnUm3amzVKABzR63ZuOloMF0NFz308tK21p82NxOK5NhtPSqkUTMVlvq3uE-v5zuF-0j4oD5tTiU1id1+eErXywcrrXj13Lu0UqmO2exnsHxc7lMr73rufhkfe7dd+urqkJ6-H4cvs+PlcZt+Vk+EnmwaTreVJlke-4foS4EPiBAHtn+Q5UiO7awbuJ5kIqEFIc+mFflyrg8rAHjfL8QgYKwdDAuszggo4UwQvylg8PwgiIqi3ImCoagAkK3bqpSNKWiySqcfQfJQpY1j4rAIoemQkpkFevqQeSin3sB6HFkpTbvvaOkdue-HkpSgbYTmUoabWF5VoUr4qTh8b4VpJlSr+DkWSJhnfrZ4GIZ5MGaTZrZSghHm2ahQXGc+o66apMVjlFT7TnFOEpd5cFQWu4UAVuSUroe-mgYSh5ocFUHKVmaVUlZS7lchn7mcVCZldFI7uVVP7OfVMV+TlUGBdZbVUmFnXFZFQ3JeSWFFRhWFoYRbgYlMvJmJJMKsfCxqAM-pgBAVmJXHYrxGAEnugnKSJnIHeJa0WIQ0nCvWCnkpVG57up3XReahX9Z6pX5bZr03iFZmtU+TlNSDLUAyDHVvbDn3g9WkPFoUg11V9oWpZ5E0Y1NsUow1BNg-JgkzrNUEziTxXZWNuWIwV2PFf9k2XkzAG1UZ+P2XTUHQ6zxVw8DUFAQLAF9bzRPo1zK6jfDUG4zLoF4YTuHzZphFEUtCC0OCEl3egLFwuxaIYodPG4idxnPQZjKXYaRGMetgpW3Jtm0-Lnp5WLqM-ZLAYs3jnlA3pAacz5UPs6j-NB7ZQuh7mDO+VHnrSxHqNy8LDZJwB-YU0TiU+0T5O-TFVMw1lKcxd7sfivuJVVyOgdKxzjc1TnfNt4SMctyLXei7XA1d2nmVE5nocoR3DUq-navOYRmLEfAzhfD8fzjKgAS6LgIjEBvYIKM8CzLKIFF0J8ngAFTXzft93-fD+P0-z-X8AnjkgAdIABUpsoECAgGQD+xQQQAD5YCQnQAQDQCBSJ-DPoUYEhQXB0WcB0bAihOCzB+LAfAuBeC8AAIKYEwAACnINRFwABKRBLgpj8HIgg94qCFCQlgCQ+hsBECwBBIqNoiAAA8Z8P78AcKgDQfCADUEjKErVgCAWBTB+DCKYNIEhuD8FkPWIgVwiBKGUI6IveBH86CKE0GovBvBNGOG0bIXR+iFAeFoJgdAqBFCYGQLAeBmx4DoMwYgbB6jeBsPIWsWxAQAByzRGjNFaJgahRQpiwPImQRBB9F4NDpGbG6kIDZGzYsaa6JijqWxkgiQp+sBQPVkivWgbgDGeMAYEEEgRImsHqagQBTsDbSRBOQYxFSpJ4naZ0gZG04S9JGbdAUeTUDDOMdxHEPS+lFIttJep8i16KPQMo1RHT7FOJcW4jxHTvEbN+FsnZJCESABpvUAgAZDMABzxgAvxQkYEAAOsgBElD36BKIaQs+9izliAubwFRJD4H2Kvi-aFMLYX3zfgopRoLVEImwGIbAAArXg6L0VfI6CAWApiiDoDmFgJYsBfCAD28wA8wrTEqKvMisAACKhQQRCJJWSkhsJWDoDQKA7lvLUD9KmcxWEggQQgmRGiexiLtnIqudcwojynmiA5ZgclHyvkMuBUisFLLAXAEJWIIgKB8C8EUAEIg8BrXADhXa+1T834EqJeIJgPKKU0pYDAteQgmXSjZegSiH9gU8q5fwHlfKQECrQMKnJ0yxWoAlVKvF2qQVgpudKZVtg3VEE1d82Vly-WQttQ60tpanWGpJB-ThnBzWWuqIAaHdfCACSbXwz1AwrMWXibVvrHQgk8YGugwac0kJIc4sQlDuFgKmM41x7jYDjvmcU6SH9TV1vQGIK5NtqQprcDKzZuqUXXMzc87N7q82psPSQplJJi1lvvXait1Jq1rotUQJtrb23Uh7cy2k-ahEhvQKO8dk7QFUAULOo5C6N2xqYvdPEw7Q0kK3hgAAShwaQ6BQPTqIpB+dKH0DoYcNs199at2KQjCm2p9i90dALfKpl1J9EIGtax61QA */  