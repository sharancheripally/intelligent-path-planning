#include <iostream>
#include <vector>
#include <queue>
#include <tuple>
#include <algorithm>
#include <cmath>
using namespace std;
using Point = pair<int,int>;
vector<Point> search(const vector<vector<int>>& grid, Point start, Point goal, bool heuristic) {
    int h=grid.size(), w=grid[0].size();
    vector<vector<int>> dist(h,vector<int>(w,1000000000));
    vector<vector<Point>> parent(h,vector<Point>(w,{-1,-1}));
    using Node=tuple<int,int,int,int>;
    priority_queue<Node,vector<Node>,greater<Node>> q;
    auto estimate=[&](int x,int y){return heuristic ? abs(x-goal.first)+abs(y-goal.second):0;};
    dist[start.second][start.first]=0;
    q.emplace(estimate(start.first,start.second),0,start.first,start.second);
    int dx[]={1,-1,0,0},dy[]={0,0,1,-1};
    while(!q.empty()){
        auto [f,g,x,y]=q.top(); q.pop();
        if(g!=dist[y][x]) continue;
        if(Point{x,y}==goal){
            vector<Point> route;
            Point p=goal;
            while(p.first!=-1){route.push_back(p);p=parent[p.second][p.first];}
            reverse(route.begin(),route.end());
            return route;
        }
        for(int i=0;i<4;i++){
            int nx=x+dx[i],ny=y+dy[i];
            if(nx<0||nx>=w||ny<0||ny>=h||grid[ny][nx]) continue;
            if(g+1<dist[ny][nx]){
                dist[ny][nx]=g+1;
                parent[ny][nx]={x,y};
                q.emplace(g+1+estimate(nx,ny),g+1,nx,ny);
            }
        }
    }
    return {};
}
int main(){
    vector<vector<int>> grid(20,vector<int>(20,0));
    for(int y=0;y<19;y++) grid[y][10]=1;
    for(bool astar:{true,false}){
        auto route=search(grid,{0,0},{19,19},astar);
        cout<<(astar?"A*":"Dijkstra")<<": "<<route.size()<<" nodes\n";
    }
}
