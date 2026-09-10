window.TINY_UNIVERSE = {
  "manifest": {
    "python": "3.11.6 (tags/v3.11.6:8b6ee5b, Oct  2 2023, 14:57:12) [MSC v.1935 64 bit (AMD64)]",
    "source_sha256": {
      "working\\support_decoration_extension_fiber_gate.py": "661f10b75022e26faa0adeac95f098aa546863f6e98a1f3b5f58a7b56506147e",
      "working\\support_split_occurrence_normalization_gate.py": "30b7ed181db939ff1688106e7aae3cf50709fb3d75438cd0b44e63f10dbbacad",
      "working\\support_pair_contact_sectors.py": "e98caf410b28f9577ee78f4db418a1432dad5b50ac0b6e288b9d4c5efff7e27d",
      "working\\support_joint_release_resolvent.py": "3b0964b73d991b9f075df1b4ef86c0a1886cd8d721cc15877af64a8ba849f774",
      "working\\support_asymmetric_boundary_matching.py": "15991223c62edbea09469ec1086a4702818e94f1036d1725c0fd8221aa03543f",
      "working\\support_live_spectator_branch.py": "ecda35b1d44240efb9de73a014bae5c2b93ed70e256b7ae7aa7b04ef12a4ef1c",
      "working\\support_side_rejoin_transfer.py": "4b545064b42d82a9525e5cd15fcad636c8905a7e0504d0bd65aeb070ec612fa1",
      "working\\support_joint_rejoin_interface.py": "584019e131ef851daf69d80a9f801b15a24d8f269f3f3ac670f684429e681a87",
      "working\\support_three_carrier_rejoin.py": "0b2e0454d6e6df11d71424f9daa9f2f17d624c82d82de7ef87911fa32b44941b",
      "working\\support_rejoin_original_boundary.py": "038a68d555ebbb310cebd167cd36a33e5229b4386ac18fe462fbd1190ba3b6a8",
      "working\\support_side_rejoin_cp_assembly.py": "09625d3db40c743ffe5994f004ce62ecf9b5c8fb46714413506516128895c40a",
      "working\\support_pair_renewal_criterion.py": "734d4d2be94dc9dcc3c35ea922502b01ec90ba3b5957f5d0ca50f10a1b1f58b3",
      "working\\support_regenerative_pair_component.py": "5c821ae621e2c8457d0f706a4267a3b2755ac03cb07d5b8c7fe113be41fafb75",
      "working\\support_regenerative_exchange_gate.py": "59c84c94254319aec881b1a8203f3167e81090bd26161c82d1b2ce7ff5db1ebe",
      "working\\support_joint_regenerative_exchange_feasibility.py": "b003b33753474c2cc2d03c72168739b0fb4de50b15a71d7ed29ec91a395d5590",
      "working\\support_unordered_exchange_support_gate.py": "e17cfb0ceec66f4cf556ffdb75bdc249a145d14e4333761440e805bb1507db4e",
      "working\\support_exchange_owner_guard.py": "aa6b420a5497f163ad2d7f0cce1ccc497ab423f7ab4c686f5b722dbe197f61dd",
      "working\\support_guarded_exchange_law.py": "da5cb3c58002c0ffe8507737f249b5cd8dac29db9aca3917f08b683caff48019",
      "working\\support_guarded_exchange_interval.py": "9c4dc2691d3d27aa05d071ccf1bba21db4c17d1e6c431f4cd3fe9ab90e2764fb",
      "working\\support_atomic_exchange_branching.py": "51be74b4734e454b3cb8f759cb54f490b212ac6dedb2df365fa595c36d0eb570",
      "tiny_universe\\run.py": "75c837537ca4524de3bd2530a5126cc02e73bd4f1ecb5a295ea95630a4489bda",
      "tiny_universe\\viewer.html": "2fe4cd8b84e913651525dbdcd0030d578d804960526628bc40ef66d553eef34a",
      "working\\support_guarded_exchange_interval.json": "3d35cf8689a46fc412607d78d0abf580589f48f69a54c63e6542c798c9b29795"
    },
    "model": "restricted atomic exchange branching; no inter-unit contacts",
    "charge_group": "Z3 x Z3",
    "initial_state": "one seed R with total charge (0,0)",
    "amplitude_convention": "positive native square roots; input phases retained",
    "event_semantics": "conditioned instrument trajectories; not coherent superposition of distinct geometries",
    "record_semantics": "coherent retained registers; displaying a marginal is not publication or measurement",
    "probability_method": "exact rational conditional basis weights and certified root intervals; no center-law renormalization",
    "randomness": "Python seeded PRNG, one 64-bit grid deviate per sampled event; certified interval comparison, not an ideal continuous-randomness sampler",
    "not_implemented": [
      "cross-unit coupling",
      "observer access or publication",
      "coherent superposition of distinct event histories",
      "physical geometry"
    ],
    "display_approximations": "amplitudes, marginal displays and reduced purity use floating point",
    "not_derived": [
      "event menu and core/spectator roles",
      "unit grouping and fork choice",
      "half-budget allocation",
      "five pinned law coordinates",
      "initial state",
      "physical metric, dimension or continuum",
      "internal observer publication mechanism"
    ]
  },
  "traces": [
    {
      "mode": "guided",
      "seed": 7,
      "requested_steps": 9,
      "max_terms": 20000,
      "status": "completed requested events",
      "snapshots": [
        {
          "step": 0,
          "event_count": 1,
          "unit_count": 1,
          "support_terms": 1,
          "live_count": 1,
          "record_slots": 0,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 1.0,
          "live_diagonal_purity": 1.0,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "R",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            }
          ],
          "record_marginals": [],
          "units": [
            {
              "kind": "seed",
              "roles": [
                [
                  "R"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "S",
              "inputs": [
                "R"
              ],
              "owners": [
                0
              ],
              "mode": "prepare",
              "active": false,
              "effect": "1",
              "probability": 1.0,
              "interval": [
                "1",
                "1"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "R",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1",
              "amplitude": [
                1.0,
                0.0
              ],
              "archive_slots": 0
            }
          ]
        },
        {
          "step": 1,
          "event_count": 2,
          "unit_count": 1,
          "support_terms": 9,
          "live_count": 2,
          "record_slots": 1,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 1.0000000000000022,
          "live_diagonal_purity": 0.1111111111111111,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(R)",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(R)",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(R)"
                ],
                [
                  "S1(R)"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "S",
              "inputs": [
                "S0(R)"
              ],
              "owners": [
                1
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.5069061388405203,
              "interval": [
                "8917587085155/17592186044416",
                "8917587117923/17592186044416"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "S1(R)"
              ],
              "owners": [
                1
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.49309386115947973,
              "interval": [
                "8674598926493/17592186044416",
                "8674598959261/17592186044416"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(R)",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(R)",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(R)",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            }
          ]
        },
        {
          "step": 2,
          "event_count": 3,
          "unit_count": 1,
          "support_terms": 81,
          "live_count": 3,
          "record_slots": 2,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.11111111111111255,
          "live_diagonal_purity": 0.012345679012345668,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(R)",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(S0(R))",
                  "S1(S0(R))"
                ],
                [
                  "S1(R)"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "S",
              "inputs": [
                "S1(R)"
              ],
              "owners": [
                1
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.5931208602123661,
              "interval": [
                "40758955091/68719476736",
                "40758955219/68719476736"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20343956989381695,
              "interval": [
                "27960521453/137438953472",
                "27960521709/137438953472"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20343956989381695,
              "interval": [
                "27960521453/137438953472",
                "27960521709/137438953472"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            }
          ]
        },
        {
          "step": 3,
          "event_count": 4,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 4,
          "record_slots": 3,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.11111111111116209,
          "live_diagonal_purity": 0.001371742112482837,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S0(S1(R))",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(S0(R))",
                  "S1(S0(R))"
                ],
                [
                  "S0(S1(R))",
                  "S1(S1(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "Ki",
              "inputs": [
                "S0(S0(R))",
                "S0(S1(R))"
              ],
              "owners": [
                2,
                3
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.03464992421174884,
              "interval": [
                "304783948387/8796093022208",
                "304783964771/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                2,
                3
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.03464992421174884,
              "interval": [
                "304783948387/8796093022208",
                "304783964771/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S1(R))",
                "S1(S0(R))"
              ],
              "owners": [
                3,
                2
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.03464992421174884,
              "interval": [
                "304783948387/8796093022208",
                "304783964771/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S1(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                2,
                3
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.03464992421174884,
              "interval": [
                "304783948387/8796093022208",
                "304783964771/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20308271903888908,
              "interval": [
                "1786334479677/8796093022208",
                "1786334496061/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S1(R))"
              ],
              "owners": [
                3
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.22761743253761324,
              "interval": [
                "2002144101885/8796093022208",
                "2002144118269/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20308271903888908,
              "interval": [
                "1786334479677/8796093022208",
                "1786334496061/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S1(R))"
              ],
              "owners": [
                3
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.22761743253761324,
              "interval": [
                "2002144101885/8796093022208",
                "2002144118269/8796093022208"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            }
          ]
        },
        {
          "step": 4,
          "event_count": 5,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 4,
          "record_slots": 5,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.001371742112482837,
          "live_diagonal_purity": 0.001371742112482837,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S0(S1(R))",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(S1(R))",
                  "S1(S0(R))"
                ],
                [
                  "S0(S0(R))",
                  "S1(S1(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "Ki",
              "inputs": [
                "S1(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                2,
                3
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.33402672737798866,
              "interval": [
                "5876260315457/17592186044416",
                "5876260348225/17592186044416"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.2848356068715816,
              "interval": [
                "5010880971775/17592186044416",
                "5010881004543/17592186044416"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S1(R))"
              ],
              "owners": [
                3
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.38113766575042973,
              "interval": [
                "104766323563/274877906944",
                "104766324075/274877906944"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 5
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 5
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 5
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 5
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 5
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 5
            }
          ]
        },
        {
          "step": 5,
          "event_count": 6,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 4,
          "record_slots": 7,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.001371742112482837,
          "live_diagonal_purity": 0.001371742112482837,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S0(S1(R))",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(S1(R))",
                  "S1(S1(R))"
                ],
                [
                  "S0(S0(R))",
                  "S1(S0(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "F",
              "inputs": [
                "S0(S0(R))",
                "S1(S0(R))"
              ],
              "owners": [
                4,
                5
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.47066564993849624,
              "interval": [
                "4140018831025/8796093022208",
                "4140018847409/8796093022208"
              ]
            },
            {
              "kind": "F",
              "inputs": [
                "S0(S1(R))",
                "S1(S1(R))"
              ],
              "owners": [
                4,
                5
              ],
              "mode": "ordinary",
              "active": true,
              "effect": "1",
              "probability": 0.17644478335381564,
              "interval": [
                "3104049438943/17592186044416",
                "3104049471711/17592186044416"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S1(R))",
                "S1(S1(R))"
              ],
              "owners": [
                4,
                5
              ],
              "mode": "ordinary",
              "active": true,
              "effect": "1",
              "probability": 0.3528895667076881,
              "interval": [
                "6208098894271/17592186044416",
                "6208098927039/17592186044416"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            }
          ]
        },
        {
          "step": 6,
          "event_count": 7,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 3,
          "record_slots": 9,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.01235170717592591,
          "live_diagonal_purity": 0.01235170717592591,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "F(S0(S1(R)),S1(S1(R)))",
              "owner": 6,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "name": "S0(S0(R))",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0004",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "F(S0(S1(R)),S1(S1(R)))"
                ],
                [
                  "S0(S0(R))",
                  "S1(S0(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "F",
              "inputs": [
                "S0(S0(R))",
                "S1(S0(R))"
              ],
              "owners": [
                4,
                5
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.5931208602123661,
              "interval": [
                "40758955091/68719476736",
                "40758955219/68719476736"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "F(S0(S1(R)),S1(S1(R)))"
              ],
              "owners": [
                6
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.4068791397876339,
              "interval": [
                "27960521517/68719476736",
                "27960521645/68719476736"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 9
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 9
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(S0(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 9
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(S0(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 9
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(S0(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 9
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(S0(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 9
            }
          ]
        },
        {
          "step": 7,
          "event_count": 8,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 2,
          "record_slots": 11,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.1111653645833335,
          "live_diagonal_purity": 0.1111653645833335,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "F(S0(S0(R)),S1(S0(R)))",
              "owner": 7,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "name": "F(S0(S1(R)),S1(S1(R)))",
              "owner": 6,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0004",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0007",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0007",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "F(S0(S1(R)),S1(S1(R)))"
                ],
                [
                  "F(S0(S0(R)),S1(S0(R)))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "Ki",
              "inputs": [
                "F(S0(S0(R)),S1(S0(R)))",
                "F(S0(S1(R)),S1(S1(R)))"
              ],
              "owners": [
                7,
                6
              ],
              "mode": "fork",
              "active": false,
              "effect": "1",
              "probability": 0.28878395168817406,
              "interval": [
                "1270085247089/4398046511104",
                "1270085255281/4398046511104"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "F(S0(S0(R)),S1(S0(R)))"
              ],
              "owners": [
                7
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.30433690852419204,
              "interval": [
                "1338487874639/4398046511104",
                "1338487882831/4398046511104"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "F(S0(S1(R)),S1(S1(R)))"
              ],
              "owners": [
                6
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.4068791397876339,
              "interval": [
                "27960521517/68719476736",
                "27960521645/68719476736"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 11
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 11
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 11
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 11
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 11
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 11
            }
          ]
        },
        {
          "step": 8,
          "event_count": 9,
          "unit_count": 2,
          "support_terms": 729,
          "live_count": 2,
          "record_slots": 13,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.1111653645833335,
          "live_diagonal_purity": 0.1111653645833335,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "F(S0(S0(R)),S1(S0(R)))",
              "owner": 8,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "name": "F(S0(S1(R)),S1(S1(R)))",
              "owner": 8,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0004",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0007",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0007",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0008",
              "owner": 6,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0008",
              "owner": 7,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            }
          ],
          "units": [
            {
              "kind": "seed",
              "roles": [
                [
                  "F(S0(S0(R)),S1(S0(R)))"
                ]
              ],
              "budget": "1/2"
            },
            {
              "kind": "seed",
              "roles": [
                [
                  "F(S0(S1(R)),S1(S1(R)))"
                ]
              ],
              "budget": "1/2"
            }
          ],
          "menu": [
            {
              "kind": "S",
              "inputs": [
                "F(S0(S0(R)),S1(S0(R)))"
              ],
              "owners": [
                8
              ],
              "mode": "prepare",
              "active": false,
              "effect": "1",
              "probability": 0.5,
              "interval": [
                "1/2",
                "1/2"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "F(S0(S1(R)),S1(S1(R)))"
              ],
              "owners": [
                8
              ],
              "mode": "prepare",
              "active": false,
              "effect": "1",
              "probability": 0.5,
              "interval": [
                "1/2",
                "1/2"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 13
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 13
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 13
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 13
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 13
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S1(S0(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/11664",
              "amplitude": [
                0.03817690394090426,
                0.0
              ],
              "archive_slots": 13
            }
          ]
        },
        {
          "step": 9,
          "event_count": 10,
          "unit_count": 2,
          "support_terms": 6561,
          "live_count": 3,
          "record_slots": 14,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.11116536458333202,
          "live_diagonal_purity": 0.012351707175925956,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "F(S0(S1(R)),S1(S1(R)))",
              "owner": 8,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "name": "S0(F(S0(S0(R)),S1(S0(R))))",
              "owner": 9,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(F(S0(S0(R)),S1(S0(R))))",
              "owner": 9,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0004",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0007",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0007",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0008",
              "owner": 6,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0008",
              "owner": 7,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            },
            {
              "tag": "e0009",
              "owner": 8,
              "probabilities": [
                0.10416666666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667,
                0.11197916666666667
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(F(S0(S0(R)),S1(S0(R))))"
                ],
                [
                  "S1(F(S0(S0(R)),S1(S0(R))))"
                ]
              ],
              "budget": "1/2"
            },
            {
              "kind": "seed",
              "roles": [
                [
                  "F(S0(S1(R)),S1(S1(R)))"
                ]
              ],
              "budget": "1/2"
            }
          ],
          "menu": [
            {
              "kind": "S",
              "inputs": [
                "F(S0(S1(R)),S1(S1(R)))"
              ],
              "owners": [
                8
              ],
              "mode": "prepare",
              "active": false,
              "effect": "1",
              "probability": 0.5,
              "interval": [
                "1/2",
                "1/2"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "S0(F(S0(S0(R)),S1(S0(R))))"
              ],
              "owners": [
                9
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.25345306942026014,
              "interval": [
                "8917587085155/35184372088832",
                "8917587117923/35184372088832"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "S1(F(S0(S0(R)),S1(S0(R))))"
              ],
              "owners": [
                9
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.24654693057973986,
              "interval": [
                "8674598926493/35184372088832",
                "8674598959261/35184372088832"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(F(S0(S0(R)),S1(S0(R))))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(F(S0(S0(R)),S1(S0(R))))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "17/104976",
              "amplitude": [
                0.012725634646968088,
                0.0
              ],
              "archive_slots": 14
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(F(S0(S0(R)),S1(S0(R))))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(F(S0(S0(R)),S1(S0(R))))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "17/104976",
              "amplitude": [
                0.012725634646968088,
                0.0
              ],
              "archive_slots": 14
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(F(S0(S0(R)),S1(S0(R))))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(F(S0(S0(R)),S1(S0(R))))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "17/104976",
              "amplitude": [
                0.012725634646968088,
                0.0
              ],
              "archive_slots": 14
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(F(S0(S0(R)),S1(S0(R))))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(F(S0(S0(R)),S1(S0(R))))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "17/104976",
              "amplitude": [
                0.012725634646968088,
                0.0
              ],
              "archive_slots": 14
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(F(S0(S0(R)),S1(S0(R))))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(F(S0(S0(R)),S1(S0(R))))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "17/104976",
              "amplitude": [
                0.012725634646968088,
                0.0
              ],
              "archive_slots": 14
            },
            {
              "live": [
                [
                  "F(S0(S1(R)),S1(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S0(F(S0(S0(R)),S1(S0(R))))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(F(S0(S0(R)),S1(S0(R))))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "17/104976",
              "amplitude": [
                0.012725634646968088,
                0.0
              ],
              "archive_slots": 14
            }
          ]
        }
      ],
      "stopped_before": null,
      "events": [
        {
          "id": 0,
          "kind": "root",
          "owners": [],
          "mode": "supplied neutral seed"
        },
        {
          "id": 1,
          "kind": "S",
          "inputs": [
            "R"
          ],
          "owners": [
            0
          ],
          "outputs": [
            "S0(R)",
            "S1(R)"
          ],
          "mode": "prepare",
          "active": false,
          "effect": "1",
          "probability": 1.0,
          "probability_interval": [
            "1",
            "1"
          ],
          "record_slots_added": 1,
          "tag": "e0001",
          "selection": "guided legal event; not sampled",
          "draw": null
        },
        {
          "id": 2,
          "kind": "S",
          "inputs": [
            "S0(R)"
          ],
          "owners": [
            1
          ],
          "outputs": [
            "S0(S0(R))",
            "S1(S0(R))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.5069061388405203,
          "probability_interval": [
            "8917587085155/17592186044416",
            "8917587117923/17592186044416"
          ],
          "record_slots_added": 1,
          "tag": "e0002",
          "selection": "guided legal event; not sampled",
          "draw": null
        },
        {
          "id": 3,
          "kind": "S",
          "inputs": [
            "S1(R)"
          ],
          "owners": [
            1
          ],
          "outputs": [
            "S0(S1(R))",
            "S1(S1(R))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.5931208602123661,
          "probability_interval": [
            "40758955091/68719476736",
            "40758955219/68719476736"
          ],
          "record_slots_added": 1,
          "tag": "e0003",
          "selection": "guided legal event; not sampled",
          "draw": null
        },
        {
          "id": 4,
          "kind": "Ki",
          "inputs": [
            "S0(S0(R))",
            "S0(S1(R))"
          ],
          "owners": [
            2,
            3
          ],
          "outputs": [
            "S0(S0(R))",
            "S0(S1(R))"
          ],
          "mode": "exchange",
          "active": false,
          "effect": "1",
          "probability": 0.03464992421174884,
          "probability_interval": [
            "304783948387/8796093022208",
            "304783964771/8796093022208"
          ],
          "record_slots_added": 2,
          "tag": "e0004",
          "selection": "guided legal event; not sampled",
          "draw": null
        },
        {
          "id": 5,
          "kind": "Ki",
          "inputs": [
            "S1(S0(R))",
            "S1(S1(R))"
          ],
          "owners": [
            2,
            3
          ],
          "outputs": [
            "S1(S0(R))",
            "S1(S1(R))"
          ],
          "mode": "exchange",
          "active": false,
          "effect": "1",
          "probability": 0.33402672737798866,
          "probability_interval": [
            "5876260315457/17592186044416",
            "5876260348225/17592186044416"
          ],
          "record_slots_added": 2,
          "tag": "e0005",
          "selection": "guided legal event; not sampled",
          "draw": null
        },
        {
          "id": 6,
          "kind": "F",
          "inputs": [
            "S0(S1(R))",
            "S1(S1(R))"
          ],
          "owners": [
            4,
            5
          ],
          "outputs": [
            "F(S0(S1(R)),S1(S1(R)))"
          ],
          "mode": "ordinary",
          "active": true,
          "effect": "1",
          "probability": 0.17644478335381564,
          "probability_interval": [
            "3104049438943/17592186044416",
            "3104049471711/17592186044416"
          ],
          "record_slots_added": 2,
          "tag": "e0006",
          "selection": "guided legal event; not sampled",
          "draw": null
        },
        {
          "id": 7,
          "kind": "F",
          "inputs": [
            "S0(S0(R))",
            "S1(S0(R))"
          ],
          "owners": [
            4,
            5
          ],
          "outputs": [
            "F(S0(S0(R)),S1(S0(R)))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.5931208602123661,
          "probability_interval": [
            "40758955091/68719476736",
            "40758955219/68719476736"
          ],
          "record_slots_added": 2,
          "tag": "e0007",
          "selection": "guided legal event; not sampled",
          "draw": null
        },
        {
          "id": 8,
          "kind": "Ki",
          "inputs": [
            "F(S0(S0(R)),S1(S0(R)))",
            "F(S0(S1(R)),S1(S1(R)))"
          ],
          "owners": [
            7,
            6
          ],
          "outputs": [
            "F(S0(S0(R)),S1(S0(R)))",
            "F(S0(S1(R)),S1(S1(R)))"
          ],
          "mode": "fork",
          "active": false,
          "effect": "1",
          "probability": 0.28878395168817406,
          "probability_interval": [
            "1270085247089/4398046511104",
            "1270085255281/4398046511104"
          ],
          "record_slots_added": 2,
          "tag": "e0008",
          "selection": "guided legal event; not sampled",
          "draw": null
        },
        {
          "id": 9,
          "kind": "S",
          "inputs": [
            "F(S0(S0(R)),S1(S0(R)))"
          ],
          "owners": [
            8
          ],
          "outputs": [
            "S0(F(S0(S0(R)),S1(S0(R))))",
            "S1(F(S0(S0(R)),S1(S0(R))))"
          ],
          "mode": "prepare",
          "active": false,
          "effect": "1",
          "probability": 0.5,
          "probability_interval": [
            "1/2",
            "1/2"
          ],
          "record_slots_added": 1,
          "tag": "e0009",
          "selection": "guided legal event; not sampled",
          "draw": null
        }
      ],
      "ordered_history_probability_interval": [
        "104603944442780436352625094729079840081767171284225021259290406953616941585462631615/1989292945639146568621528992587283360401824603189390869761855907572637988050133502132224",
        "104603953469505456205056509796863455872772123915866977383786703018283678687676490175/1989292945639146568621528992587283360401824603189390869761855907572637988050133502132224"
      ],
      "final_state_sha256": "6c3c592bc0c6a503fea76d2eb96c9d31467be089c6fdefa8d488f5aae6cce737"
    },
    {
      "mode": "sampled",
      "seed": 7,
      "requested_steps": 8,
      "max_terms": 20000,
      "status": "completed requested events",
      "snapshots": [
        {
          "step": 0,
          "event_count": 1,
          "unit_count": 1,
          "support_terms": 1,
          "live_count": 1,
          "record_slots": 0,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 1.0,
          "live_diagonal_purity": 1.0,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "R",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            }
          ],
          "record_marginals": [],
          "units": [
            {
              "kind": "seed",
              "roles": [
                [
                  "R"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "S",
              "inputs": [
                "R"
              ],
              "owners": [
                0
              ],
              "mode": "prepare",
              "active": false,
              "effect": "1",
              "probability": 1.0,
              "interval": [
                "1",
                "1"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "R",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1",
              "amplitude": [
                1.0,
                0.0
              ],
              "archive_slots": 0
            }
          ]
        },
        {
          "step": 1,
          "event_count": 2,
          "unit_count": 1,
          "support_terms": 9,
          "live_count": 2,
          "record_slots": 1,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 1.0000000000000022,
          "live_diagonal_purity": 0.1111111111111111,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(R)",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(R)",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(R)"
                ],
                [
                  "S1(R)"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "S",
              "inputs": [
                "S0(R)"
              ],
              "owners": [
                1
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.5069061388405203,
              "interval": [
                "8917587085155/17592186044416",
                "8917587117923/17592186044416"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "S1(R)"
              ],
              "owners": [
                1
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.49309386115947973,
              "interval": [
                "8674598926493/17592186044416",
                "8674598959261/17592186044416"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(R)",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(R)",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            },
            {
              "live": [
                [
                  "S0(R)",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(R)",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/9",
              "amplitude": [
                0.3333333333333333,
                0.0
              ],
              "archive_slots": 1
            }
          ]
        },
        {
          "step": 2,
          "event_count": 3,
          "unit_count": 1,
          "support_terms": 81,
          "live_count": 3,
          "record_slots": 2,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.11111111111111255,
          "live_diagonal_purity": 0.012345679012345668,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(R)",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(S0(R))",
                  "S1(S0(R))"
                ],
                [
                  "S1(R)"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "S",
              "inputs": [
                "S1(R)"
              ],
              "owners": [
                1
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.5931208602123661,
              "interval": [
                "40758955091/68719476736",
                "40758955219/68719476736"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20343956989381695,
              "interval": [
                "27960521453/137438953472",
                "27960521709/137438953472"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20343956989381695,
              "interval": [
                "27960521453/137438953472",
                "27960521709/137438953472"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(R)",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/81",
              "amplitude": [
                0.1111111111111111,
                0.0
              ],
              "archive_slots": 2
            }
          ]
        },
        {
          "step": 3,
          "event_count": 4,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 4,
          "record_slots": 3,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.11111111111116209,
          "live_diagonal_purity": 0.001371742112482837,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S0(S1(R))",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(S0(R))",
                  "S1(S0(R))"
                ],
                [
                  "S0(S1(R))",
                  "S1(S1(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "Ki",
              "inputs": [
                "S0(S0(R))",
                "S0(S1(R))"
              ],
              "owners": [
                2,
                3
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.03464992421174884,
              "interval": [
                "304783948387/8796093022208",
                "304783964771/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                2,
                3
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.03464992421174884,
              "interval": [
                "304783948387/8796093022208",
                "304783964771/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S1(R))",
                "S1(S0(R))"
              ],
              "owners": [
                3,
                2
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.03464992421174884,
              "interval": [
                "304783948387/8796093022208",
                "304783964771/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S1(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                2,
                3
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.03464992421174884,
              "interval": [
                "304783948387/8796093022208",
                "304783964771/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20308271903888908,
              "interval": [
                "1786334479677/8796093022208",
                "1786334496061/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S1(R))"
              ],
              "owners": [
                3
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.22761743253761324,
              "interval": [
                "2002144101885/8796093022208",
                "2002144118269/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20308271903888908,
              "interval": [
                "1786334479677/8796093022208",
                "1786334496061/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S1(R))"
              ],
              "owners": [
                3
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.22761743253761324,
              "interval": [
                "2002144101885/8796093022208",
                "2002144118269/8796093022208"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 3
            }
          ]
        },
        {
          "step": 4,
          "event_count": 5,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 4,
          "record_slots": 4,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.012345679012347037,
          "live_diagonal_purity": 0.001371742112482837,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S0(S1(R))",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S0(S0(R))",
                  "S1(S0(R))"
                ],
                [
                  "S0(S1(R))",
                  "S1(S1(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "Ki",
              "inputs": [
                "S0(S0(R))",
                "S0(S1(R))"
              ],
              "owners": [
                2,
                3
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.058020122120126416,
              "interval": [
                "1020700766273/17592186044416",
                "1020700799041/17592186044416"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                2,
                4
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.08010154660053104,
              "interval": [
                "704580646929/8796093022208",
                "704580663313/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S1(R))",
                "S1(S0(R))"
              ],
              "owners": [
                3,
                2
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.058020122120126416,
              "interval": [
                "1020700766273/17592186044416",
                "1020700799041/17592186044416"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S1(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                2,
                4
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.08010154660053104,
              "interval": [
                "704580646929/8796093022208",
                "704580663313/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20467118986653077,
              "interval": [
                "225038352105/1099511627776",
                "225038354153/1099511627776"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S1(R))"
              ],
              "owners": [
                3
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.31441428282573725,
              "interval": [
                "1382808635527/4398046511104",
                "1382808643719/4398046511104"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.20467118986653077,
              "interval": [
                "225038352105/1099511627776",
                "225038354153/1099511627776"
              ]
            }
          ],
          "center_row_residual": 1.1368683772161603e-13,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 4
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 4
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 4
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 4
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 4
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 4
            }
          ]
        },
        {
          "step": 5,
          "event_count": 6,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 4,
          "record_slots": 6,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.001371742112482837,
          "live_diagonal_purity": 0.001371742112482837,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S0(S1(R))",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S1(S0(R))",
                  "S1(S1(R))"
                ],
                [
                  "S0(S0(R))",
                  "S0(S1(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "Ki",
              "inputs": [
                "S0(S1(R))",
                "S1(S0(R))"
              ],
              "owners": [
                3,
                2
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.33402672737798866,
              "interval": [
                "5876260315457/17592186044416",
                "5876260348225/17592186044416"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S0(S1(R))"
              ],
              "owners": [
                3
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.38113766575042973,
              "interval": [
                "104766323563/274877906944",
                "104766324075/274877906944"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.2848356068715816,
              "interval": [
                "5010880971775/17592186044416",
                "5010881004543/17592186044416"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 6
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 6
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 6
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 6
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 6
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 6
            }
          ]
        },
        {
          "step": 6,
          "event_count": 7,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 4,
          "record_slots": 7,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.001371742112482837,
          "live_diagonal_purity": 0.001371742112482837,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S0(S1(R))",
              "owner": 6,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S1(S0(R))",
                  "S1(S1(R))"
                ],
                [
                  "S0(S0(R))",
                  "S0(S1(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "F",
              "inputs": [
                "S0(S0(R))",
                "S0(S1(R))"
              ],
              "owners": [
                5,
                6
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.1947009103568007,
              "interval": [
                "1712607310815/8796093022208",
                "1712607327199/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S1(R))",
                "S1(S0(R))"
              ],
              "owners": [
                6,
                2
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.4611513470016462,
              "interval": [
                "4056330137351/8796093022208",
                "4056330153735/8796093022208"
              ]
            },
            {
              "kind": "T",
              "inputs": [
                "S1(S0(R))"
              ],
              "owners": [
                2
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.3441477426415531,
              "interval": [
                "1513577774733/4398046511104",
                "1513577782925/4398046511104"
              ]
            }
          ],
          "center_row_residual": 0.0,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 7
            }
          ]
        },
        {
          "step": 7,
          "event_count": 8,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 4,
          "record_slots": 8,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.001371742112482837,
          "live_diagonal_purity": 0.001371742112482837,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "S0(S0(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S0(S1(R))",
              "owner": 6,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 7,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0007",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S1(S0(R))",
                  "S1(S1(R))"
                ],
                [
                  "S0(S0(R))",
                  "S0(S1(R))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "F",
              "inputs": [
                "S0(S0(R))",
                "S0(S1(R))"
              ],
              "owners": [
                5,
                6
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.37387255709398914,
              "interval": [
                "6577235564915/17592186044416",
                "6577235597683/17592186044416"
              ]
            },
            {
              "kind": "F",
              "inputs": [
                "S1(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                7,
                5
              ],
              "mode": "ordinary",
              "active": true,
              "effect": "1",
              "probability": 0.14015865051339915,
              "interval": [
                "1232848519591/8796093022208",
                "1232848535975/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S0(S1(R))",
                "S1(S0(R))"
              ],
              "owners": [
                6,
                7
              ],
              "mode": "exchange",
              "active": false,
              "effect": "1",
              "probability": 0.20565149136575656,
              "interval": [
                "1808929640017/8796093022208",
                "1808929656401/8796093022208"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S1(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                7,
                5
              ],
              "mode": "ordinary",
              "active": true,
              "effect": "1",
              "probability": 0.2803173010267983,
              "interval": [
                "1232848523687/4398046511104",
                "1232848531879/4398046511104"
              ]
            }
          ],
          "center_row_residual": -5.684341886080802e-14,
          "amplitude_preview": [
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 8
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 8
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 8
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 8
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 8
            },
            {
              "live": [
                [
                  "S0(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S0(S1(R))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 8
            }
          ]
        },
        {
          "step": 8,
          "event_count": 9,
          "unit_count": 1,
          "support_terms": 729,
          "live_count": 3,
          "record_slots": 10,
          "global_norm_exact": "1",
          "global_state_pure": true,
          "charge_sectors": {
            "(0, 0)": "1"
          },
          "live_purity": 0.012345679012345668,
          "live_diagonal_purity": 0.012345679012345668,
          "purity_status": "numeric partial-trace diagnostic",
          "marginals": [
            {
              "name": "F(S0(S0(R)),S0(S1(R)))",
              "owner": 8,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S0(R))",
              "owner": 7,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "name": "S1(S1(R))",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "record_marginals": [
            {
              "tag": "e0001",
              "owner": 0,
              "probabilities": [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
              ]
            },
            {
              "tag": "e0002",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0003",
              "owner": 1,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0004",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0005",
              "owner": 4,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0006",
              "owner": 3,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0007",
              "owner": 2,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0008",
              "owner": 5,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            },
            {
              "tag": "e0008",
              "owner": 6,
              "probabilities": [
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111,
                0.1111111111111111
              ]
            }
          ],
          "units": [
            {
              "kind": "exchange",
              "roles": [
                [
                  "S1(S0(R))",
                  "S1(S1(R))"
                ],
                [
                  "F(S0(S0(R)),S0(S1(R)))"
                ]
              ],
              "budget": "1"
            }
          ],
          "menu": [
            {
              "kind": "F",
              "inputs": [
                "S1(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                7,
                5
              ],
              "mode": "ordinary",
              "active": true,
              "effect": "1",
              "probability": 0.22235122043957745,
              "interval": [
                "488955502599/2199023255552",
                "488955506695/2199023255552"
              ]
            },
            {
              "kind": "Ki",
              "inputs": [
                "S1(S0(R))",
                "S1(S1(R))"
              ],
              "owners": [
                7,
                5
              ],
              "mode": "ordinary",
              "active": true,
              "effect": "1",
              "probability": 0.4447024408791549,
              "interval": [
                "488955503623/1099511627776",
                "488955505671/1099511627776"
              ]
            },
            {
              "kind": "S",
              "inputs": [
                "F(S0(S0(R)),S0(S1(R)))"
              ],
              "owners": [
                8
              ],
              "mode": "ordinary",
              "active": false,
              "effect": "1",
              "probability": 0.3329463386813245,
              "interval": [
                "5857253916505/17592186044416",
                "5857253949273/17592186044416"
              ]
            }
          ],
          "center_row_residual": 5.684341886080802e-14,
          "amplitude_preview": [
            {
              "live": [
                [
                  "F(S0(S0(R)),S0(S1(R)))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 10
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S0(S1(R)))",
                  [
                    0,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 10
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S0(S1(R)))",
                  [
                    0,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    0,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 10
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S0(S1(R)))",
                  [
                    1,
                    0
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    0
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 10
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S0(S1(R)))",
                  [
                    1,
                    1
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    2
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 10
            },
            {
              "live": [
                [
                  "F(S0(S0(R)),S0(S1(R)))",
                  [
                    1,
                    2
                  ]
                ],
                [
                  "S1(S0(R))",
                  [
                    0,
                    0
                  ]
                ],
                [
                  "S1(S1(R))",
                  [
                    2,
                    1
                  ]
                ]
              ],
              "weight": "1/729",
              "amplitude": [
                0.037037037037037035,
                0.0
              ],
              "archive_slots": 10
            }
          ]
        }
      ],
      "stopped_before": null,
      "events": [
        {
          "id": 0,
          "kind": "root",
          "owners": [],
          "mode": "supplied neutral seed"
        },
        {
          "id": 1,
          "kind": "S",
          "inputs": [
            "R"
          ],
          "owners": [
            0
          ],
          "outputs": [
            "S0(R)",
            "S1(R)"
          ],
          "mode": "prepare",
          "active": false,
          "effect": "1",
          "probability": 1.0,
          "probability_interval": [
            "1",
            "1"
          ],
          "record_slots_added": 1,
          "tag": "e0001",
          "selection": "certified interval inverse-CDF",
          "draw": "2185628715165996679/2305843009213693952"
        },
        {
          "id": 2,
          "kind": "S",
          "inputs": [
            "S0(R)"
          ],
          "owners": [
            1
          ],
          "outputs": [
            "S0(S0(R))",
            "S1(S0(R))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.5069061388405203,
          "probability_interval": [
            "8917587085155/17592186044416",
            "8917587117923/17592186044416"
          ],
          "record_slots_added": 1,
          "tag": "e0002",
          "selection": "certified interval inverse-CDF",
          "draw": "7283207964119141687/18446744073709551616"
        },
        {
          "id": 3,
          "kind": "S",
          "inputs": [
            "S1(R)"
          ],
          "owners": [
            1
          ],
          "outputs": [
            "S0(S1(R))",
            "S1(S1(R))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.5931208602123661,
          "probability_interval": [
            "40758955091/68719476736",
            "40758955219/68719476736"
          ],
          "record_slots_added": 1,
          "tag": "e0003",
          "selection": "certified interval inverse-CDF",
          "draw": "55670460027386437/1152921504606846976"
        },
        {
          "id": 4,
          "kind": "T",
          "inputs": [
            "S1(S1(R))"
          ],
          "owners": [
            3
          ],
          "outputs": [
            "S1(S1(R))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.22761743253761324,
          "probability_interval": [
            "2002144101885/8796093022208",
            "2002144118269/8796093022208"
          ],
          "record_slots_added": 1,
          "tag": "e0004",
          "selection": "certified interval inverse-CDF",
          "draw": "15149836622520594227/18446744073709551616"
        },
        {
          "id": 5,
          "kind": "Ki",
          "inputs": [
            "S0(S0(R))",
            "S1(S1(R))"
          ],
          "owners": [
            2,
            4
          ],
          "outputs": [
            "S0(S0(R))",
            "S1(S1(R))"
          ],
          "mode": "exchange",
          "active": false,
          "effect": "1",
          "probability": 0.08010154660053104,
          "probability_interval": [
            "704580646929/8796093022208",
            "704580663313/8796093022208"
          ],
          "record_slots_added": 2,
          "tag": "e0005",
          "selection": "certified interval inverse-CDF",
          "draw": "1736392818365009963/18446744073709551616"
        },
        {
          "id": 6,
          "kind": "T",
          "inputs": [
            "S0(S1(R))"
          ],
          "owners": [
            3
          ],
          "outputs": [
            "S0(S1(R))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.38113766575042973,
          "probability_interval": [
            "104766323563/274877906944",
            "104766324075/274877906944"
          ],
          "record_slots_added": 1,
          "tag": "e0006",
          "selection": "certified interval inverse-CDF",
          "draw": "1343817664035010879/2305843009213693952"
        },
        {
          "id": 7,
          "kind": "T",
          "inputs": [
            "S1(S0(R))"
          ],
          "owners": [
            2
          ],
          "outputs": [
            "S1(S0(R))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.3441477426415531,
          "probability_interval": [
            "1513577774733/4398046511104",
            "1513577782925/4398046511104"
          ],
          "record_slots_added": 1,
          "tag": "e0007",
          "selection": "certified interval inverse-CDF",
          "draw": "16781078052021535861/18446744073709551616"
        },
        {
          "id": 8,
          "kind": "F",
          "inputs": [
            "S0(S0(R))",
            "S0(S1(R))"
          ],
          "owners": [
            5,
            6
          ],
          "outputs": [
            "F(S0(S0(R)),S0(S1(R)))"
          ],
          "mode": "ordinary",
          "active": false,
          "effect": "1",
          "probability": 0.37387255709398914,
          "probability_interval": [
            "6577235564915/17592186044416",
            "6577235597683/17592186044416"
          ],
          "record_slots_added": 2,
          "tag": "e0008",
          "selection": "certified interval inverse-CDF",
          "draw": "3960482443532127989/18446744073709551616"
        }
      ],
      "ordered_history_probability_interval": [
        "534769076043522890014094233925106432644997762533867630405437509870338436590687612625/1989292945639146568621528992587283360401824603189390869761855907572637988050133502132224",
        "534769104671405499832215969431014307247422301018654866070317249229832694058066860625/1989292945639146568621528992587283360401824603189390869761855907572637988050133502132224"
      ],
      "final_state_sha256": "f503829efcac627d4b12262d43a5eb30eae923c69933c5652491ec8e3cbb5f38"
    }
  ]
};
