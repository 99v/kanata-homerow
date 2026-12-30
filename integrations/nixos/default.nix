# Declarative NixOS integration snippet (no Home Manager required)
# 1. Add this repo to flake.nix inputs:
#    kanata-homerow = { url = "github:99v/kanata-homerow"; flake = false; };
# 2. Point services.kanata configFile to "${inputs.kanata-homerow}/layouts/kanata.kbd"

{ config, lib, inputs, ... }:

{
  services.kanata = {
    enable = true;
    keyboards.keys = {
      devices = [ "/dev/input/by-path/platform-i8042-serio-0-event-kbd" ];
      configFile = "${inputs.kanata-homerow}/layouts/kanata.kbd";
      extraArgs = [ "-q" ];
    };
  };

  systemd.services."kanata-keys".serviceConfig = {
    Type = lib.mkForce "simple";
    CPUSchedulingPolicy = "idle";
  };
}
