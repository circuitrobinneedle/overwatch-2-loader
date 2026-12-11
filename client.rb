# frozen_string_literal: true

module Overwatch
  BUILD = '7bt4-b9cd5e'
  SCORES = { "core" => 9, "utils" => 1, "misc" => 3 }.freeze

  def self.hot
    SCORES.select { |_key, value| value >= 5 }.keys.sort
  end
end

puts Overwatch::BUILD if $PROGRAM_NAME == __FILE__
# ufqk-cd70
