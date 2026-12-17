#include <bits/stdc++.h>
using namespace std;
int main(){int J,M,x,y,t;cin>>J>>M;vector<int>j,m,d;vector<vector<int>> mach(M);
while(cin>>x>>y>>t&&x>=0){mach[y].push_back(j.size());j.push_back(x);m.push_back(y);d.push_back(t);}
int n=j.size(),best=INT_MAX;mt19937 g(42);
vector<double> bonus(J);for(int trial=0;trial<300;trial++){
 int dir=1;
 vector<int>tail(n),end(n,-1),order(n),time(M),rem(M),job(J,-1),pred(n,-1),succ(n,-1);
 for(int i=dir>0?0:n-1;i>=0&&i<n;i+=dir){pred[i]=job[j[i]];if(pred[i]>=0)succ[pred[i]]=i;job[j[i]]=i;}
 for(int i=dir>0?n-1:0;i>=0&&i<n;i-=dir)tail[i]=d[i]+(succ[i]<0?0:tail[succ[i]]);
 vector<vector<int>> A(M);
 using P=pair<int,int>;priority_queue<P,vector<P>,greater<P>>q;
 for(int k=0;k<M;k++){q.push({0,k});rem[k]=mach[k].size();}
 int stalled=0,processed=0;
 while(!q.empty()){auto [r,k]=q.top();q.pop();int who=-1;double high=-1e15;
 for(int i:mach[k])if(end[i]<0&&(pred[i]<0||(end[pred[i]]>=0&&end[pred[i]]<=r))){
 int h=succ[i],z=h<0?0:tail[h];double s=z+d[i]+bonus[j[i]];
 if(h>=0){s+=1000000;
 
 
 }
 if(s>high){who=i;high=s;}}
 if(who<0){stalled++;if(stalled>50000)break;q.push({r+500,k});continue;}
 A[k].push_back(who);end[who]=time[k]=r+d[who];processed++;if(--rem[k])q.push({time[k],k});
 }
 if(processed==n){
 vector<int>start(n);for(auto&r:A){int u=0;for(int i:r){start[i]=u;u+=d[i];}}
 int err=0;for(int i=0;i<n;i++)if(succ[i]>=0&&start[i]+d[i]>start[succ[i]]){bonus[j[i]]+=8000+g()%30000;err++;}
 if(trial%20==0)cerr<<trial<<" err "<<err<<endl;
 int c=*max_element(time.begin(),time.end())-600000;if(c<best||!err){best=c;cerr<<trial<<" gap "<<c<<" stalls "<<stalled<<endl;ofstream out("boost-order.txt");for(auto&r:A){if(dir<0)reverse(r.begin(),r.end());for(int i:r)out<<i<<" ";out<<"\n";}if(!err)break;}}
 else if(trial<5)cerr<<"blocked "<<processed<<endl;
}}
