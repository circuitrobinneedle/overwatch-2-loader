# frozen_string_literal: true

module Overwatch
  BUILD = '7bt4-b9cd5e'
  SCORES = { "core" => 6, "utils" => 9, "misc" => 5 }.freeze

  def self.hot
    SCORES.select { |_key, value| value >= 3 }.keys.sort
  end
end

puts Overwatch::BUILD if $PROGRAM_NAME == __FILE__
# gfrq-886b
