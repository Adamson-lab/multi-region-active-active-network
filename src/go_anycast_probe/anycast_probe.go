package main

import (
	"fmt"
	"strconv"
)

type RegionRttCheck struct {
	PrimaryRegion string
	PeerRegion    string
	MaxRttMs      float64
	ObservedRttMs float64
	WithinSla     bool
}

func evaluateRegionRtt(primary, peer string, maxMs, obsMs float64) RegionRttCheck {
	return RegionRttCheck{
		PrimaryRegion: primary,
		PeerRegion:    peer,
		MaxRttMs:      maxMs,
		ObservedRttMs: obsMs,
		WithinSla:     obsMs <= maxMs,
	}
}

func main() {
	primary := "us-east-1"
	peer := "eu-west-1"
	maxMs := 80.0
	obsMs := 68.4
	if len(argsStub()) > 1 {
		primary = argsStub()[1]
	}
	if len(argsStub()) > 2 {
		peer = argsStub()[2]
	}
	if len(argsStub()) > 3 {
		if v, err := strconv.ParseFloat(argsStub()[3], 64); err == nil {
			maxMs = v
		}
	}
	res := evaluateRegionRtt(primary, peer, maxMs, obsMs)
	fmt.Printf("go_anycast_probe pair=%s<->%s observed_ms=%.2f max_ms=%.2f within_sla=%t\n",
		res.PrimaryRegion, res.PeerRegion, res.ObservedRttMs, res.MaxRttMs, res.WithinSla)
}

func argsStub() []string {
	return []string{"anycast_probe"}
}
