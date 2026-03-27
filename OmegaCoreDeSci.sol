// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

contract OmegaCoreDeSci {
    string public name = "OMEGA-CORE";
    string public symbol = "OMEGA";
    uint8 public decimals = 18;
    uint256 public totalSupply;

    address public architect;
    uint256 public researchTreasury;
    uint256 public exchangeRate = 1000;

    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event EnergyInjected(address indexed contributor, uint256 ethAmount, uint256 tokensMinted);
    event ResearchFunded(uint256 amount, string purpose);

    modifier onlyArchitect() {
        require(msg.sender == architect, "UNAUTHORIZED");
        _;
    }

    constructor() {
        architect = msg.sender;
    }

    function injectEnergy() public payable {
        require(msg.value > 0, "ZERO_ENERGY");
        uint256 tokensToMint = msg.value * exchangeRate;
        
        totalSupply += tokensToMint;
        balanceOf[msg.sender] += tokensToMint;
        researchTreasury += msg.value;

        emit Transfer(address(0), msg.sender, tokensToMint);
        emit EnergyInjected(msg.sender, msg.value, tokensToMint);
    }

    function allocateResearchFunds(uint256 amount, address payable destination, string memory purpose) public onlyArchitect {
        require(amount <= researchTreasury, "INSUFFICIENT_FUNDS");
        require(destination != address(0), "INVALID_DESTINATION");

        researchTreasury -= amount;
        destination.transfer(amount);

        emit ResearchFunded(amount, purpose);
    }

    function transfer(address to, uint256 value) public returns (bool success) {
        require(balanceOf[msg.sender] >= value, "INSUFFICIENT_BALANCE");
        balanceOf[msg.sender] -= value;
        balanceOf[to] += value;
        emit Transfer(msg.sender, to, value);
        return true;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }

    function transferFrom(address from, address to, uint256 value) public returns (bool success) {
        require(value <= balanceOf[from], "INSUFFICIENT_BALANCE");
        require(value <= allowance[from][msg.sender], "ALLOWANCE_EXCEEDED");
        
        balanceOf[from] -= value;
        balanceOf[to] += value;
        allowance[from][msg.sender] -= value;
        
        emit Transfer(from, to, value);
        return true;
    }
}
