# Awesome Performance Testing

> A curated list of tools for performance testing, benchmarking, load generation and diagnostics across services, APIs, protocols and data systems.

Entries are in alphabetical order within each section; order does not imply preference.
Want to add a tool? Read the [contribution guidelines](.github/CONTRIBUTING.md) first.

## Contents

- [HTTP load generators](#http-load-generators)
  - [General-purpose](#general-purpose)
  - [Fixed request rate](#fixed-request-rate)
  - [HTTP/2 and HTTP/3](#http2-and-http3)
- [Load testing frameworks](#load-testing-frameworks)
  - [Scripted scenarios](#scripted-scenarios)
  - [Distributed and platforms](#distributed-and-platforms)
  - [Libraries](#libraries)
- [Protocol and system benchmarks](#protocol-and-system-benchmarks)
  - [gRPC and GraphQL](#grpc-and-graphql)
  - [DNS](#dns)
  - [Messaging](#messaging)
  - [Databases and key-value stores](#databases-and-key-value-stores)
  - [Storage](#storage)
  - [Kubernetes and networking](#kubernetes-and-networking)
  - [Blockchain](#blockchain)
  - [Other protocols](#other-protocols)
- [Traffic capture and replay](#traffic-capture-and-replay)
- [Network fault and latency simulation](#network-fault-and-latency-simulation)
- [DoS simulation](#dos-simulation)
- [HTTP and API clients](#http-and-api-clients)
  - [Command line](#command-line)
  - [Terminal UI](#terminal-ui)
  - [Desktop and web](#desktop-and-web)
- [API testing and mocking](#api-testing-and-mocking)
- [Debugging and analysis](#debugging-and-analysis)
- [Hosted services](#hosted-services)
- [Related lists](#related-lists)

## HTTP load generators

Command-line tools that drive HTTP traffic at a target.

### General-purpose

- [ab](https://httpd.apache.org/docs/current/programs/ab.html) - ApacheBench. Single-threaded; pinning with [`taskset`](https://man7.org/linux/man-pages/man1/taskset.1.html) can help. `C`
- [ali](https://github.com/nakabonne/ali) - Generate HTTP load and plot the results in real-time. `Go`
- [apib](https://github.com/apigee/apib) - Most of the features of ApacheBench (`ab`), also designed as a [more modern replacement](https://github.com/apigee/apib#design). `C`
- [autocannon](https://github.com/mcollina/autocannon) - Fast HTTP/1.1 benchmarking tool. `Node.js`
- [ballast](https://github.com/synoet/ballast) - A simple API load testing tool to compare performance snapshots of your API. `Rust`
- [baton](https://github.com/americanexpress/baton) - HTTP load testing. `Go`
- [beast](https://github.com/jjmrocha/beast) - Stress testing for RESTful APIs. `Go`
- [benchttp](https://github.com/siadat/benchttp) - HTTP server benchmarking tool, implements the most commonly used features of [ab](https://httpd.apache.org/docs/current/programs/ab.html). `Go`
- [bombardier](https://github.com/codesenberg/bombardier) - Fast crossplatform HTTP benchmarking tool. `Go`
- [cassowary](https://github.com/rogerwelin/cassowary) - Modern, intuitive and cross-platform HTTP(S) load testing tool. `Go`
- [clobbr](https://github.com/parsecph/clobbr) - A tool to check the speed and resilience of API endpoints against multiple parallel or sequence requests. `JavaScript`
- [cryload](https://github.com/sdogruyol/cryload) - Cross-platform HTTP load testing CLI, `ab`/`wrk` alternative with JSON/CSV output for CI/CD. `Crystal`
- [curl-loader](http://curl-loader.sourceforge.net/) - Performance loading of various application services and traffic generation. `C`
- [fasthttploader](https://github.com/hagen1778/fasthttploader) - Benchmark (kinda ab) with autoadjustment and charts based on fasthttp library. `Go`
- [go-wrk](https://github.com/tsliwowicz/go-wrk) - A HTTP benchmarking tool based in spirit on the excellent wrk tool ([`wg/wrk`](https://github.com/wg/wrk)). `Go`
- [gobench](https://github.com/cmpxchg16/gobench) - HTTP/HTTPS load testing and benchmarking tool. `Go`
- [gocannon](https://github.com/kffl/gocannon) - A lightweight HTTP benchmarking tool, intended to measure changes in backend application performance over time. `Go`
- [gohttpbench](https://github.com/parkghost/gohttpbench) - `ab`-like benchmark tool run on multi-core cpu. `Go`
- [goku](https://github.com/k-nasa/goku) - HTTP load testing application. `Rust`
- [goku-bench](https://github.com/jcaromiq/goku) - A HTTP load testing tool built out of a need to drill HTTP services inspired by [drill](https://github.com/fcsonline/drill) and [vegeta](https://github.com/tsenart/vegeta). `Rust`
- [gopayloader](https://github.com/domsolutions/gopayloader) - HTTP/S benchmark/load testing cross-platform tool with optional JWT generation, inspired by [bombardier](https://github.com/codesenberg/bombardier). `Go`
- [goperf](https://github.com/gnulnx/goperf) - `Go` based load tester with a simple intuitive command line syntax.
- [hey](https://github.com/rakyll/hey) - HTTP(S) load generator, ApacheBench (`ab`) replacement, formerly known as [__rakyll/boom__](https://github.com/rakyll/boom). `Go`
- [htstress](https://github.com/arut/htstress) - Multithreaded high-load HTTP benchmarking tool (>5K rps), Linux only. `C`
- [httperf](https://github.com/httperf/httperf) - Difficult configuration, slow and single threaded. `C`
- [httpit](https://github.com/gonetx/httpit) - A rapid http(s) benchmark tool. `Go`
- [hurl (edgio)](https://github.com/edgio/hurl) - HTTP server load test and parallel [curl](https://github.com/curl/curl) utilities. `C++`
- [kaioken](https://github.com/lance0/kaioken) - Fast HTTP load testing with real-time TUI and built-in regression detection. `Rust`
- [loadtest](https://github.com/alexfernandez/loadtest) - A `JavaScript` package for load testing with HTTP/S and WebSockets support and API for easy integration.
- [loadtesttoolbox](https://github.com/ecoAPM/LoadTestToolbox) - Lightweight tools for load testing web applications. `C#`
- [mgun](https://github.com/byorty/mgun) - A modern tool for load testing HTTP servers. `Go`
- [minigun](https://github.com/wayfair-incubator/minigun) - Simple Kubernetes native HTTP benchmark tool. `Go`
- [Netling](https://github.com/hallatore/netling) - Load tester client for easy web testing. `C#`
- [oha](https://github.com/hatoo/oha) - HTTP load generator, inspired by rakyll/hey with tui animation. `Rust`
- [pewpew](https://github.com/bengadbois/pewpew) - Flexible HTTP command line stress testing tool for websites and web services. `Go`
- [plow](https://github.com/six-ddc/plow) - A high-performance HTTP benchmarking tool with real-time web UI and terminal displaying. `Go`
- [pounce](https://github.com/fredrikwidlund/pounce) - Event-driven, with a `wrk`-like interface, aiming for lower latency and higher throughput. `C`
- [pywrkr](https://github.com/kurok/pywrkr) - `ab`/`wrk`-inspired benchmarking CLI with latency percentiles, virtual-user simulation, rate limiting, traffic profiles, HAR import, and SLO/threshold checks for CI. `Python`
- [reqstress](https://github.com/utkusen/reqstress) - A benchmarking&stressing tool that can send raw HTTP requests. `Go`
- [sarin](https://github.com/aykhans/sarin) - A high-performance HTTP load testing tool built with `Go` and fasthttp.
- [sb](https://github.com/aliostad/SuperBenchmarker) - SuperBenchmarker, ApacheBench ([ab](https://httpd.apache.org/docs/current/programs/ab.html)) on steroids. `C#`
- [siege](https://github.com/JoeDog/siege) - Multithreaded concurrent connections and slow single-user. `C`
- [slapper](https://github.com/ikruglov/slapper) - Simple load testing tool with real-time updated histogram of request timings. `Go`
- [sniper](https://github.com/lubia/sniper) - Powerful & high-performance http load tester. `Go`
- [spiko](https://github.com/trinhminhtriet/spiko) - A fast, `Rust`-based load testing tool with a beautiful TUI for real-time insights.
- [thrash](https://github.com/TylerBrock/thrash) - HTTP Micro Benchmarker. `Go`
- [vex](https://github.com/vamsiikrishna/vex) - A small `PHP` app that sends some load to a web application.
- [weighttp](https://github.com/lighttpd/weighttp) - Multithreaded, but slower than htstress without keepalive. `C`
- [welle](https://github.com/rylev/welle) - Ab (Apache Benchmark) like tool. `Rust`
- [wrk](https://github.com/wg/wrk) - Multithreaded HTTP benchmarking tool with Lua scripting. `-c` sets open connections; keep-alive is on by default (disable with `-H "Connection: close"`). `C` `Lua`
- [xargs + curl](https://man7.org/linux/man-pages/man1/xargs.1.html) - `seq 0 10000 | xargs -P 100 -I {} curl http://localhost:8080/` for restricted environments.

### Fixed request rate

You set the request rate, which matters when measuring latency under a known load (see coordinated omission).

- [encarno](https://github.com/undera/encarno) - Load generator for HTTP with high throughput and high precision. `Go`
- [fortio](https://github.com/fortio/fortio) - Load testing library and command line tool and web UI. Allows to specify a set query-per-second load and record latency histograms and other useful stats. `Go`
- [slow_cooker](https://github.com/BuoyantIO/slow_cooker) - A load tester focused on lifecycle issues and long-running tests, service with a predictable load and concurrency level for a long period of time. `Go`
- [vegeta](https://github.com/tsenart/vegeta) - HTTP load testing tool and library. `Go`
- [wrk2](https://github.com/giltene/wrk2) - Constant-throughput, correct latency recording variant of [wrk](https://github.com/wg/wrk). `C` `Lua`
- [zrk](https://github.com/zoxy-io/zrk) - A constant-throughput load generator in Zig ⚡.

### HTTP/2 and HTTP/3

- [h2load](https://nghttp2.org/documentation/h2load-howto.html) - Benchmarking tool for HTTP/2 and HTTP/1.1. It supports SSL/TLS and clear text for all supported protocols. `C`/`C++`
- [http_bench](https://github.com/linkxzhou/http_bench) - A HTTP(/1/2/3) and WebSockets stress testing tool, with both single and distributed modes. `Go`
- [rewrk](https://github.com/lnx-search/rewrk) - A more modern http framework benchmarker supporting HTTP/1 and HTTP/2 benchmarks. `Rust`
- [tquic_client](https://crates.io/crates/tquic_tools) - A high-performance HTTP/3 benchmarking tool. `Rust`

## Load testing frameworks

Scenarios written as code or configuration.

### Scripted scenarios

- [artillery](https://github.com/artilleryio/artillery) - A modern load and functional testing toolkit written in `Node.js`, with test scenario scripting in `JavaScript`.
- [chaperon](https://github.com/polleverywhere/chaperon) - HTTP service performance & load testing framework. `Elixir`
- [drill](https://github.com/fcsonline/drill) - Drill is a HTTP load testing application inspired by Ansible syntax. `Rust`
- [gatling](https://gatling.io) - High performance load testing framework based on Scala, Akka and Netty. `Scala`
- [goose](https://github.com/tag1consulting/goose) - A modern, high-performance and flexible distributed HTTP(S) load testing tool. `Rust`
- [jmeter](https://jmeter.apache.org/) - Apache JMeter, designed to load test both static and dynamic resources. `Java`
- [k6](https://github.com/grafana/k6) - A modern load testing tool scriptable in ES6 JS with support for HTTP/1.1, HTTP/2.0 and WebSocket. `Go`
- [locust](https://locust.io/) - Easy-to-use, distributed load testing tool with real-time web UI. Simulates a swarm of concurrent users, the behavior of each of them is defined by your python code. Written in `Python`
- [molotov](https://github.com/tarekziade/molotov) - A simple `Python` 3.7+ tool to write load tests.
- [NBomber](https://github.com/PragmaticFlow/NBomber) - Modern and flexible load testing framework for Pull and Push scenarios, designed to test any system regardless a protocol (HTTP/WebSockets/AMQP etc) or a semantic model (Pull/Push). `F#`
- [salvo](https://github.com/tarekziade/salvo) - A simple HTTP(S) load testing tool like [boom](https://github.com/tarekziade/boom), but based on [molotov](https://github.com/loads/molotov). `Python`
- [taurus](https://github.com/Blazemeter/taurus) - Automation-friendly framework for continuous load testing wrapping JMeter, Gatling, Locust and k6, with YAML/JSON definitions. `Python`
- [tsung](http://tsung.erlang-projects.org/) - Simulate stress users in order to test the scalability and performance of IP based client/server applications `HTTP`, `WebDAV`, `SOAP`, `PostgreSQL`, `MySQL`, `LDAP` and `Jabber`/`XMPP` servers. `Erlang`
- [yandex-tank](https://github.com/yandex/yandex-tank) - Load and performance benchmark tool built around the [phantom](https://github.com/yandex-load/phantom) generator. `Python` `C++`

### Distributed and platforms

- [ddosify](https://github.com/getanteon/anteon/tree/master/ddosify_engine) - High-performance load testing engine, now maintained as part of Anteon. `Go`
- [goad](https://github.com/goadapp/goad) - Goad is an AWS Lambda powered, highly distributed, load testing tool. `Go`
- [grinder](https://github.com/cossme/grinder) - A distributed load testing framework written in `Java`, with test scenario scripting in `Jython` and `Clojure`.
- [mzbench](https://github.com/mzbench/mzbench) - Expressive, scalable load testing tool, with multiple protocols support. `Erlang`
- [ngrinder](https://github.com/naver/ngrinder) - Enterprise level performance testing solution based on [The Grinder](https://github.com/cossme/grinder). `Java`
- [predator](https://github.com/Zooz/predator) - A distributed open-source platform for load testing APIs using custom version of [artillery](https://github.com/artilleryio/artillery) as load testing engine. `Node.js`
- [tank](https://github.com/intuit/Tank) - A cloud native load testing platform. `Java`
- [terjang](https://github.com/andylibrian/terjang) - Scalable HTTP load testing tool built on [vegeta](https://github.com/tsenart/vegeta). `Go`

### Libraries

- [bender](https://github.com/pinterest/bender) - An easy-to-use library for creating load testing applications. `Go`
- [f1](https://github.com/form3tech-oss/f1) - A flexible load testing framework using `Go` for test scenarios.
- [fbender](https://github.com/facebookarchive/fbender) - Load-testing command line tool for generic network protocols (`HTTP`, `DNS`, `DHCP`, …). Archived. `Go`
- [jetty-load-generator](https://github.com/jetty-project/jetty-load-generator) - An API for load testing HTTP servers, based on Jetty's HttpClient and `Java` 11+.
- [node-vegeta](https://github.com/jbarabander/node-vegeta) - `Node.js` bindings for the [vegeta](https://github.com/tsenart/vegeta) load testing library.
- [pandora](https://github.com/yandex/pandora) - A load generator in `Go`, with built-in HTTP/S and HTTP/2 support and load scenarios in `Go`.
- [ponos](https://github.com/klarna/ponos) - Simple yet powerful load generator. `Erlang`
- [rlt](https://github.com/wfxr/rlt) - A universal load testing framework for `Rust`, with real-time TUI support.
- [trunks](https://github.com/tsenart/trunks) - A load testing tool. `Rust`

## Protocol and system benchmarks

Load tools for targets other than plain HTTP.

### gRPC and GraphQL

- [easygraphql-load-tester](https://github.com/EasyGraphQL/easygraphql-load-tester) - A `Node.js` library created to make load testing on GraphQL based on the schema.
- [ghz](https://github.com/bojand/ghz) - Simple gRPC benchmarking and load testing tool. `Go`
- [graphql-bench](https://github.com/hasura/graphql-bench) - A versatile tool for benchmarking and load testing GraphQL services, as a CLI application or via programmatic API. `TSQL`

### DNS

- [dnsblast](https://github.com/jedisct1/dnsblast) - A simple and stupid load testing tool for DNS resolvers. `C`
- [dnsmeter](https://github.com/DNS-OARC/dnsmeter) - A tool for testing performance of nameservers and the infrastructure around it. `C++`
- [dnsperf](https://github.com/DNS-OARC/dnsperf) - DNS performance testing tools. `C`
- [dnspyre](https://github.com/Tantalor93/dnspyre) - A command-line DNS benchmark tool built to stress test and measure the performance of DNS servers. `Go`
- [flamethrower](https://github.com/DNS-OARC/flamethrower) - A DNS performance and functional testing utility, originally built as an alternative to [dnsperf](https://github.com/DNS-OARC/dnsperf). `C++`

### Messaging

- [emqtt-bench](https://github.com/emqx/emqtt-bench) - A simple MQTT v5.0 benchmark tool. `Erlang`
- [kafka-stress](https://github.com/msfidelis/kafka-stress) - CLI tool to stress Apache Kafka clusters. `Go`
- [mqperf](https://github.com/softwaremill/mqperf) - A benchmark of message queues with data replication and at-least-once delivery guarantees. `Scala`
- [mqtt-benchmark](https://github.com/krylovsk/mqtt-benchmark) - A simple MQTT (broker) benchmarking tool. `Go`
- [mqtt-stresser](https://github.com/inovex/mqtt-stresser) - Load testing tool to stress MQTT message broker. `Go`
- [mqttloader](https://github.com/dist-sys/mqttloader) - Load testing tool for MQTT, capable of benchmark test for both MQTT v5.0 and v3.1.1 brokers. `Java`
- [mqttwrk](https://github.com/bytebeamio/mqttwrk) - A [wrk](https://github.com/wg/wrk)/[wrk2](https://github.com/giltene/wrk2)-inspired tool for scale and performance testing MQTT brokers. `Rust`
- [rabbitmq-perf-test](https://github.com/rabbitmq/rabbitmq-perf-test) - RabbitMQ performance testing tool. `Java`
- [sangrenel](https://github.com/jamiealquiza/sangrenel) - Apache Kafka load testing. `Go`

### Databases and key-value stores

- [go-ycsb](https://github.com/pingcap/go-ycsb) - A Go port of Yahoo! Cloud Serving Benchmark ([YCSB](https://github.com/brianfrankcooper/YCSB)). `Go`
- [memtier_benchmark](https://github.com/redis/memtier_benchmark) - A high-throughput benchmarking tool for Redis & Memcached. `C++`
- [ndbench](https://github.com/Netflix/ndbench) - Netflix Data Store Benchmark, a pluggable cloud-enabled benchmarking tool that can be used across any data store system. `Java`
- [prometheus-benchmark](https://github.com/VictoriaMetrics/prometheus-benchmark) - Benchmark for Prometheus-compatible systems on production-like workload. `Go`
- [redisbench](https://github.com/panjiang/redisbench) - Redis & Redis cluster benchmarking tool. `Go`
- [tsbs](https://github.com/timescale/tsbs) - Time Series Benchmark Suite, a tool for comparing and evaluating databases for time series data. `Go`
- [ycsb](https://github.com/brianfrankcooper/YCSB) - Yahoo! Cloud Serving Benchmark (YCSB), a framework and common set of workloads for evaluating the performance of different "key-value" and "cloud" serving stores. `Java`

### Storage

- [diskspd](https://github.com/microsoft/diskspd) - A storage performance testing tool from the Windows, Windows Server and Cloud Server Infrastructure engineering teams at Microsoft. `C++`
- [fio](https://github.com/axboe/fio) - Flexible I/O tester. `C`
- [gosbench](https://github.com/mulbc/gosbench) - Distributed S3 performance benchmark tool with Prometheus exporter, `Go` reimplementation of [cosbench](https://github.com/intel-cloud/cosbench).
- [ioarena](https://github.com/pmwkaa/ioarena) - Embedded storage benchmarking tool. `C`
- [mongoose](https://github.com/emc-mongoose/mongoose) - Distributed storage performance testing tool. `Java`
- [os-benchmark](https://github.com/cloudmercato/os-benchmark) - Handy tool for object storage performance benchmarking. `Python`
- [ostorebench](https://github.com/EVERYGO111/OStoreBench) - A benchmark tool for distributed object storage systems. `Go`
- [warp](https://github.com/minio/warp) - S3 benchmarking tool. `Go`

### Kubernetes and networking

- [k-bench](https://github.com/vmware/k-bench) - Workload benchmark for Kubernetes. `Go`
- [k8s-bench-suite](https://github.com/InfraBuilder/k8s-bench-suite) - Simple scripts to benchmark Kubernetes cluster features. `Shell`
- [k8s-netperf](https://github.com/jtaleric/k8s-netperf) - Running networking performance tests against Kubernetes. `Go`
- [kube-burner](https://github.com/kube-burner/kube-burner) - A tool aimed at stressing Kubernetes clusters by creating or deleting a high quantity of objects. `Go`
- [kubestr](https://github.com/kastenhq/kubestr) - A collection of tools to discover, validate and evaluate Kubernetes storage options. `Go`
- [perf-tests](https://github.com/kubernetes/perf-tests) - Kubernetes-related performance testing tools and benchmarks. `Go`

### Blockchain

- [caliper](https://github.com/hyperledger-caliper/caliper) - A blockchain benchmark framework to measure performance of multiple blockchain solutions. `JavaScript`
- [chainbench](https://github.com/chainstacklabs/chainbench) - Flexible blockchain infrastructure benchmarking and load testing tool, uses [locust](https://github.com/locustio/locust) under the hood. `Python`
- [gohammer](https://github.com/tubuarge/gohammer) - A blockchain test tool designed to get performance metrics of the nodes and operation system by deploying a smart contract and calling smart contract's methods. `Go`

### Other protocols

- [amoc](https://github.com/esl/amoc) - A simple framework for running massively parallel XMPP tests in a distributed environment. `Erlang`
- [dhammer](https://github.com/ipchama/dhammer) - DHCP stress tester and benchmark tool. `Go`
- [ntpperf](https://github.com/mlichvar/ntpperf) - Tool for measuring performance of NTP servers and PTP masters.
- [rpc-perf](https://github.com/twitter/rpc-perf) - A tool for benchmarking RPC services. `Rust`
- [srs-bench](https://github.com/ossrs/srs-bench) - A HTTP/RTMP/HLS load testing and benchmarking tool. `C++`

## Traffic capture and replay

- [goreplay](https://github.com/probelabs/goreplay) - A network monitoring tool which can record live traffic, and use it for shadowing, load testing, monitoring and detailed analysis. `Go`
- [hargo](https://github.com/mrichman/hargo) - `Go` library and command line utility that parses HAR files, can convert to [curl](https://github.com/curl/curl) format, and serve as a load test driver.
- [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay) - Records the HTTP traffic of an AI coding agent and serves the recording back, so the same run re-executes with no model called. `TypeScript`
- [ripley](https://github.com/loveholidays/ripley) - HTTP traffic replay tool at multiples of the original rate. `Go`
- [tcpcopy](https://github.com/session-replay-tools/tcpcopy) - A TCP stream replay tool to support real testing of server applications. `C`

## Network fault and latency simulation

- [clumsy](https://github.com/jagt/clumsy) - Makes your network condition on Windows significantly worse, but in a controlled and interactive manner. `C`
- [comcast](https://github.com/tylertreat/comcast) - A tool designed to simulate common network problems like latency, bandwidth restrictions, and dropped/reordered/corrupted packets. `Go`
- [speedbump](https://github.com/kffl/speedbump) - A TCP proxy for simulating variable, yet predictable network latency. `Go`
- [toxiproxy](https://github.com/Shopify/toxiproxy) - A TCP proxy to simulate network and system conditions for chaos and resiliency testing. `Go`
- [trixter](https://github.com/brk0v/trixter) - A high‑performance, runtime‑tunable TCP chaos proxy. `Rust`

## DoS simulation

Only for systems you own or are explicitly authorized to test.

- [golden-eye](https://github.com/jseidl/GoldenEye) - HTTP DoS test tool using HTTP Keep Alive + NoCache as attack vector. `Python`
- [goloris](https://github.com/valyala/goloris) - Slowloris implementation for NGINX DoS testing. `Go`
- [hulk](https://github.com/grafov/hulk) - Original HULK web server DoS attack tool ported to `Go` with some additional features.
- [hulk-v3](https://github.com/Hyperclaw79/HULK-v3) - `Python` 3 compatible async HULK script for DDoS attacks.
- [inundator](https://github.com/opsengine/inundator) - A simple and high-throughput HTTP flood program. `C`/`Linux`
- [lor-axe](https://github.com/ajmwagar/lor-axe) - A multi-threaded, low-bandwidth HTTP Slowloris DoS tool that handles connections and sockets in parallel. `Rust`
- [rip](https://github.com/bjarneo/rip) - A HTTP load testing and UDP flood attack tool. `Go`
- [slowhttptest](https://github.com/shekyan/slowhttptest) - Application Layer DoS attack simulator. `C++`
- [slowloris](https://github.com/gkbrk/slowloris) - Low bandwidth DoS tool, rewrite in `Python`.

## HTTP and API clients

### Command line

- [bat](https://github.com/astaxie/bat) - cURL-like command-line tool for humans. `Go`
- [curl](https://github.com/curl/curl) - Command-line tool and library for transferring data with URL syntax ([online command builder](https://curlbuilder.com/)). `C`
- [curlie](https://curlie.io) - The power of [curl](https://curl.se) with the ease of use of [HTTPie](https://httpie.io). `Go`
- [httpcat](https://github.com/httpie/httpcat) - A simple utility for constructing raw HTTP requests on the command line. `Python`
- [httpie](https://github.com/httpie/cli) - Client, user-friendly curl replacement with intuitive UI, JSON support, syntax highlighting, wget-like downloads, extensions. `Python`
- [httpie-go](https://github.com/nojima/httpie-go) - [httpie](https://github.com/httpie/cli)-like HTTP client. `Go`
- [xh](https://github.com/ducaale/xh) - Yet another [HTTPie](https://httpie.org) clone. `Rust`

### Terminal UI

- [lazycurl](https://github.com/kbrdn1/LazyCurl) - A powerful TUI HTTP client. `Go`
- [Resterm](https://github.com/unkn0wn-root/resterm) - Terminal API client for HTTP, GraphQL, gRPC, WebSocket and SSE, built on plain `.http` files, with workflows, mocks, a CLI runner for CI, and request profiling with P95/P99 latency. `Go`
- [wuzz](https://github.com/asciimoo/wuzz) - Interactive command line tool for HTTP inspection. `Go`

### Desktop and web

- [Bruno](https://www.usebruno.com/) - Fast, Git-friendly open source API client.
- [hoppscotch](https://github.com/hoppscotch/hoppscotch) - API request builder.
- [HTTPie Desktop](https://httpie.io/desktop) - HTTPie Desktop is a cross-platform API testing client for humans. Use it to test REST, GraphQL, and HTTP APIs painlessly.
- [HttpMaster](https://www.httpmaster.net) - Professional desktop tool for HTTP testing and debugging.
- [insomnia](https://insomnia.rest/) - Simple, beautiful, and free Desktop REST API client (`Mac`, `Windows`, and `Linux`).
- [RapidAPI (Paw)](https://paw.cloud/) - For Mac is a full-featured HTTP client that lets you test and describe the APIs you build or consume.
- [Voiden](https://voiden.md/) - Offline markdown based API client.
- [Yaak](https://yaak.app/) - API client for modern developers, Call REST, GraphQL, SSE, and gRPC APIs from a simple and intuitive app.

## API testing and mocking

- [agent-qa](https://github.com/vostride/agent-qa) - Self-improving QA agent for natural-language web and mobile regression tests. `TypeScript`
- [baloo](https://github.com/h2non/baloo) - Expressive end-to-end HTTP API testing made easy. `Go`
- [DeepfakeHTTP](https://github.com/xnbox/DeepfakeHTTP) - Web server that uses HTTP dumps as a source for responses. `Java`
- [hitt](https://github.com/hougesen/hitt) - File based HTTP testing tool focused on speed and simplicity. `Rust`
- [hurl](https://github.com/Orange-OpenSource/hurl) - Hurl is a command line tool that runs HTTP requests defined in a simple plain text format.
- [Keploy](https://github.com/keploy/keploy) - Open source ai testing platform that records user traffic as test cases and mocks (infrastructure virtualisation along withDBs) and uses AI to expand the API, schema and code coverage of the backend regression test suite. It also auto-generates tests with assertions and is used for contract testing, functional and performance testing using AI.
- [Webhook Debugger, Logger & API Mocking Suite](https://apify.com/ar27111994/webhook-debugger-logger) - Enterprise-grade tool for testing, debugging, and logging incoming webhooks in real-time. `Node.js`

## Debugging and analysis

- [Bencher](https://bencher.dev/) - A suite of continuous benchmarking tools designed to catch performance regressions in CI.
- [curlconverter](https://github.com/NickCarneiro/curlconverter) - Convert curl commands to python, javascript, php.
- [httping](https://github.com/folkertvanheusden/httping) - Ping with HTTP requests, see [the project page](http://www.vanheusden.com/httping/). `C`
- [httpstat](https://github.com/reorx/httpstat) - It's like curl -v, with colours.
- [jaggr](https://github.com/rs/jaggr) - JSON Aggregation CLI, Jaggr can be used to integrate [vegeta](https://github.com/tsenart/vegeta) with [jplot](https://github.com/rs/jplot). `Go`
- [jq](https://github.com/jqlang/jq) - Lightweight and flexible command-line JSON processor. `C`
- [Parsistent](https://parsistent.com) - Free browser-based toolkit: HTTP request tester with proxy & anti-bot detection, CSS selector, XPath, regex, diff, JSON formatter.
- [Proxyman](https://proxyman.io/) - Capture HTTP(s) in a few clicks. Best-in-class native macOS app to capture, decrypt, and mock your HTTP(s) requests/ responses with powerful debugging tools.
- [redirect-checker](https://github.com/brancogao/redirect-checker) - HTTP redirect chain analyzer: detects loops, measures performance, offers multiple User-Agent presets (Cloudflare Workers). `TypeScript`

## Hosted services

Commercial and SaaS offerings.

- [BlazeMeter](https://blazemeter.com/) - Offers a cross-enterprise test automation framework for the entire technical team (developers, devops, ops and QA) throughout the product development lifecycle. Run continuous or 'on demand' testing for APIs, mobile apps and websites. Run from the cloud, on-premise or as a hybrid solution. Use with JMeter &amp; Selenium WebDriver &amp; integrate with your existing CI, CD &amp; APM tools.
- [GetPageSpeed Amplify](https://amplify.getpagespeed.com/) - Visually identify performance bottlenecks, overloaded servers, or potential DDoS attacks. Improve and optimize NGINX performance with intelligent advice and recommendations. Get alerts when something is wrong with the delivery of your application. Plan capacity and performance for web applications. Keep track of systems running NGINX. _(NGINX Amplify was [retired on January 31, 2026](https://blog.nginx.org/blog/nginx-amplify-endoflife). GetPageSpeed Amplify is a compatible replacement.)_
- [k6.io](https://k6.io/) - Open source load testing tool and SaaS for engineering teams. Powerful scripting and lots of CI/CD integration.
- [NewRelic](http://newrelic.com/) - Software analytics tool suite used by developers, ops, and software companies to understand how your applications are performing in development and production.
- [RedLine13](https://redline13.com/) - Cloud Based Load Testing to run JMeter, Gatling, or custom code load test plans at scale using low cost instance pricing.
- [tracetest](https://tracetest.io) - Use OpenTelemetry for testing and synthetic monitoring. Write your tests using `YAML`

## Related lists

- [awesome-api-clients](https://github.com/stepci/awesome-api-clients) - API clients.
- [awesome-http-clients](https://github.com/mrmykey/awesome-http-clients) - HTTP clients.
- [awesome-rest](https://github.com/marmelab/awesome-rest) - REST resources.
- [load-testing-toolkit](https://github.com/aliesbelik/load-testing-toolkit) - A related open source collection.

## Acknowledgements

Several entries and descriptions were adapted from [load-testing-toolkit](https://github.com/aliesbelik/load-testing-toolkit) by Aliaksandr Belik (MIT).
