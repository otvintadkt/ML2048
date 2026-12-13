#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <iostream>
#include <vector>
#include <random>
#include <iomanip>
#include <array>

namespace py = pybind11;

class Table {
private:
    std::mt19937 rng;
    std::vector<std::vector<int8_t>> table;
    ptrdiff_t side_len;
public:
    Table(ptrdiff_t n) : side_len(n), rng(std::random_device{}()) {
        table.resize(side_len, std::vector<int8_t>(side_len, 0));
    }
    bool random_place() {
        int32_t cnt_empty_cells = get_number_of_empty_cells();
        if (cnt_empty_cells == 0) {
            return false;
        }

        std::uniform_int_distribution<> dist(1, cnt_empty_cells);
        std::uniform_int_distribution<> dist_cell(1, 10);

        auto cell = dist(rng);
        auto val = (dist_cell(rng) == 1 ? 2 : 1);

        int32_t cnt_cur_empty_cells = 0;
        for (ptrdiff_t i = 0; i < side_len; ++i) {
            for (ptrdiff_t j = 0; j < side_len; ++j) {
                if (table[i][j] == 0 && ++cnt_cur_empty_cells == cell) {
                    table[i][j] = val;
                    return true;
                }
            }
        }
        return false;
    }
    void move_right() {
        std::vector<std::vector<bool>> setted(side_len, std::vector<bool>(side_len, false));
        for (ptrdiff_t row_id = 0; row_id < side_len; ++row_id) {
            auto& cur_row = table[row_id];
            auto& cur_setted = setted[row_id];
            for (ptrdiff_t col_id = side_len - 2; col_id >= 0; --col_id) {
                if (cur_row[col_id] == 0) continue;
                auto cur_col_id = col_id;
                while (cur_col_id < side_len - 1) {
                    if (cur_row[cur_col_id + 1] == 0) {
                        std::swap(cur_row[cur_col_id], cur_row[cur_col_id + 1]);
                        ++cur_col_id;
                    } else if (!cur_setted[cur_col_id + 1] && cur_row[cur_col_id + 1] == cur_row[cur_col_id]) {
                        cur_row[cur_col_id + 1] += 1;
                        cur_row[cur_col_id] = 0;
                        cur_setted[cur_col_id + 1] = true;
                        break;
                    } else {
                        break;
                    }
                }
            }
        }
    }
    void move_left() {
        std::vector<std::vector<bool>> setted(side_len, std::vector<bool>(side_len, false));
        for (ptrdiff_t row_id = 0; row_id < side_len; ++row_id) {
            auto& cur_row = table[row_id];
            auto& cur_setted = setted[row_id];
            for (ptrdiff_t col_id = 1; col_id < side_len; ++col_id) {
                if (cur_row[col_id] == 0) continue;
                auto cur_col_id = col_id;
                while (cur_col_id > 0) {
                    if (cur_row[cur_col_id - 1] == 0) {
                        std::swap(cur_row[cur_col_id], cur_row[cur_col_id - 1]);
                        --cur_col_id;
                    } else if (!cur_setted[cur_col_id - 1] && cur_row[cur_col_id - 1] == cur_row[cur_col_id]) {
                        cur_row[cur_col_id - 1] += 1;
                        cur_row[cur_col_id] = 0;
                        cur_setted[cur_col_id - 1] = true;
                        break;
                    } else {
                        break;
                    }
                }
            }
        }
    }
    void move_up() {
        std::vector<std::vector<bool>> setted(side_len, std::vector<bool>(side_len, false));
        for (ptrdiff_t col_id = 0; col_id < side_len; ++col_id) {
            for (ptrdiff_t row_id = 1; row_id < side_len; ++row_id) {
                if (table[row_id][col_id] == 0) continue;
                auto cur_row_id = row_id;
                while (cur_row_id > 0) {
                    if (table[cur_row_id - 1][col_id] == 0) {
                        std::swap(table[cur_row_id][col_id], table[cur_row_id - 1][col_id]);
                        --cur_row_id;
                    } else if (!setted[cur_row_id - 1][col_id] && table[cur_row_id - 1][col_id] == table[cur_row_id][col_id]) {
                        table[cur_row_id - 1][col_id] += 1;
                        table[cur_row_id][col_id] = 0;
                        setted[cur_row_id - 1][col_id] = true;
                        break;
                    } else {
                        break;
                    }
                }
            }
        }
    }
    void move_down() {
        std::vector<std::vector<bool>> setted(side_len, std::vector<bool>(side_len, false));
        for (ptrdiff_t col_id = 0; col_id < side_len; ++col_id) {
            for (ptrdiff_t row_id = side_len - 2; row_id >= 0; --row_id) {
                if (table[row_id][col_id] == 0) continue;
                auto cur_row_id = row_id;
                while (cur_row_id < side_len - 1) {
                    if (table[cur_row_id + 1][col_id] == 0) {
                        std::swap(table[cur_row_id][col_id], table[cur_row_id + 1][col_id]);
                        ++cur_row_id;
                    } else if (!setted[cur_row_id + 1][col_id] && table[cur_row_id + 1][col_id] == table[cur_row_id][col_id]) {
                        table[cur_row_id + 1][col_id] += 1;
                        table[cur_row_id][col_id] = 0;
                        setted[cur_row_id + 1][col_id] = true;
                        break;
                    } else {
                        break;
                    }
                }
            }
        }
    }
    int32_t get_number_of_empty_cells() {
        int32_t cnt = 0;
        for (auto& row : table) {
            for (auto& elem : row) {
                cnt += (elem == 0);
            }
        }
        return cnt;
    }
    bool can_move() {
        return can_move_right() || can_move_up() || can_move_left() || can_move_down();
    }
    bool can_move_right() {
        for (ptrdiff_t row_id = 0; row_id < side_len; ++row_id) {
            for (ptrdiff_t col_id = 0; col_id < side_len - 1; ++col_id) {
                if ((table[row_id][col_id] != 0 && table[row_id][col_id + 1] == 0) ||
                    (table[row_id][col_id] == table[row_id][col_id + 1] && table[row_id][col_id] != 0)) {
                        return true;
                    }
            }
        }
        return false;
    }
    bool can_move_left() {
        for (ptrdiff_t row_id = 0; row_id < side_len; ++row_id) {
            for (ptrdiff_t col_id = 0; col_id < side_len - 1; ++col_id) {
                if ((table[row_id][col_id] == 0 && table[row_id][col_id + 1] != 0) ||
                    (table[row_id][col_id] == table[row_id][col_id + 1] && table[row_id][col_id] != 0)) {
                        return true;
                    }
            }
        }
        return false;
    }
    bool can_move_up() {
        for (ptrdiff_t row_id = 0; row_id < side_len - 1; ++row_id) {
            for (ptrdiff_t col_id = 0; col_id < side_len; ++col_id) {
                if ((table[row_id][col_id] == 0 && table[row_id + 1][col_id] != 0) ||
                    (table[row_id][col_id] == table[row_id + 1][col_id] && table[row_id][col_id] != 0)) {
                        return true;
                    }
            }
        }
        return false;
    }
    bool can_move_down() {
        for (ptrdiff_t row_id = 0; row_id < side_len - 1; ++row_id) {
            for (ptrdiff_t col_id = 0; col_id < side_len; ++col_id) {
                if ((table[row_id][col_id] != 0 && table[row_id + 1][col_id] == 0) ||
                    (table[row_id][col_id] == table[row_id + 1][col_id] && table[row_id][col_id] != 0)) {
                        return true;
                    }
            }
        }
        return false;
    }
    int32_t get_score() {
        int32_t summa = 0;
        for (auto& row : table) {
            for (auto& elem : row) {
                if (elem > 1) {
                    summa += (elem - 1) * (1 << elem);
                }
            }
        }
        return summa;
    }
    friend std::ostream& operator<<(std::ostream& os, const Table& t) {
        for (auto& row : t.table) {
            for (auto& elem : row) {
                os << std::setw(4) << std::setfill(' ') << static_cast<int32_t>(elem) << " ";
            }
            os << "\n";
        }
        os << "---------------------------\n";
        return os;
    }
    std::vector<int32_t> get_table() {
        std::vector<int32_t> t(side_len * side_len);
        ptrdiff_t index = 0;
        for (auto& row : table) {
            for (auto& elem : row) {
                t[index++] = elem;
            }
        }
        return t;
    }
    std::vector<std::vector<int8_t>> get_2d_table() {
        return table;
    }
    double get_empty_cells_share() {
        return static_cast<double>(get_number_of_empty_cells()) / (side_len * side_len);
    }
    bool make_move(int32_t dir) {
        if (dir == 0) {
            if (!can_move_right()) return false;
            move_right();
        } else if (dir == 1) {
            if (!can_move_up()) return false;
            move_up();
        } else if (dir == 2) {
            if (!can_move_left()) return false;
            move_left();
        } else if (dir == 3) {
            if (!can_move_down()) return false;
            move_down();
        } else {
            return false;
        }
        random_place();
        return true;
    }
    std::vector<int32_t> get_eq_list() {
        std::vector<int32_t> eq_list;
        eq_list.reserve(2 * side_len * (side_len - 1));
        for (ptrdiff_t row_id = 0; row_id < side_len; ++row_id) {
            for (ptrdiff_t col_id = 0; col_id < side_len - 1; ++col_id) {
                eq_list.push_back(table[row_id][col_id] == table[row_id][col_id + 1]);
            }
        }
        for (ptrdiff_t row_id = 0; row_id < side_len - 1; ++row_id) {
            for (ptrdiff_t col_id = 0; col_id < side_len; ++col_id) {
                eq_list.push_back(table[row_id][col_id] == table[row_id + 1][col_id]);
            }
        }
        return eq_list;
    }
    std::vector<int32_t> get_dif_table() {
        std::vector<int32_t> dif_list;
        dif_list.reserve(2 * side_len * (side_len - 1));
        for (ptrdiff_t row_id = 0; row_id < side_len; ++row_id) {
            for (ptrdiff_t col_id = 0; col_id < side_len - 1; ++col_id) {
                dif_list.push_back(table[row_id][col_id] - table[row_id][col_id + 1]);
            }
        }
        for (ptrdiff_t row_id = 0; row_id < side_len - 1; ++row_id) {
            for (ptrdiff_t col_id = 0; col_id < side_len; ++col_id) {
                dif_list.push_back(table[row_id][col_id] - table[row_id + 1][col_id]);
            }
        }
        return dif_list;
    }
};

class Table4 {
private:
    std::mt19937 rng;
    std::array<uint16_t, 4> table;
    std::uniform_int_distribution dev_numb(1, 10);
    inline uint32_t col1(const uint16_t row) {
        return row & 0b1111'0000'0000'0000;
    }
    inline uint32_t col2(const uint16_t row) {
        return row & 0b0000'1111'0000'0000;
    }
    inline uint32_t col3(const uint16_t row) {
        return row & 0b0000'0000'1111'0000;
    }
    inline uint32_t col4(const uint16_t row) {
        return row & 0b0000'0000'0000'1111;
    }
    constexpr std::array<uint16_t, 65536> calc_move_right() {
        std::array<uint16_t, 65536> a;
        for (uint16_t row = 0; row < 65536; ++row) {
            uint16_t cur_row = row;
            std::array<bool, 4> setted{false, false, false, false};
            for (int32_t i = 2; i >= 0; --i) {
                int32_t cur_col = i;
            }
        }
    }
public:
    std::array<uint32_t, 16> get_flat_table() {
        std::array<uint32_t, 16> a;
        a[0] = col1(table[0]);
        a[1] = col2(table[0]);
        a[2] = col3(table[0]);
        a[3] = col4(table[0]);

        a[4] = col1(table[1]);
        a[5] = col2(table[1]);
        a[6] = col3(table[1]);
        a[7] = col4(table[1]);

        a[8]  = col1(table[2]);
        a[9]  = col2(table[2]);
        a[10] = col3(table[2]);
        a[11] = col4(table[2]);

        a[12] = col1(table[3]);
        a[13] = col2(table[3]);
        a[14] = col3(table[3]);
        a[15] = col4(table[3]);
        return a;
    }
    std::array<uint32_t, 24> get_dif_table() {
        std::array<uint32_t, 24> a;
        a[0] = col1(table[0]) - col2(table[0]);
        a[1] = col2(table[0]) - col3(table[0]);
        a[2] = col3(table[0]) - col4(table[0]);

        a[3] = col1(table[1]) - col2(table[1]);
        a[4] = col2(table[1]) - col3(table[1]);
        a[5] = col3(table[1]) - col4(table[1]);

        a[6] = col1(table[2]) - col2(table[2]);
        a[7] = col2(table[2]) - col3(table[2]);
        a[8] = col3(table[2]) - col4(table[2]);

        a[9 ] = col1(table[3]) - col2(table[3]);
        a[10] = col2(table[3]) - col3(table[3]);
        a[11] = col3(table[3]) - col4(table[3]);

        a[12] = col1(table[0]) - col1[table[1]];
        a[13] = col1(table[1]) - col1[table[2]];
        a[14] = col1(table[2]) - col1[table[3]];

        a[15] = col2(table[0]) - col2[table[1]];
        a[16] = col2(table[1]) - col2[table[2]];
        a[17] = col2(table[2]) - col2[table[3]];

        a[18] = col3(table[0]) - col3[table[1]];
        a[19] = col3(table[1]) - col3[table[2]];
        a[20] = col3(table[2]) - col3[table[3]];

        a[21] = col4(table[0]) - col4[table[1]];
        a[22] = col4(table[1]) - col4[table[2]];
        a[23] = col4(table[2]) - col4[table[3]];
        return a;
    }
    std::array<bool, 24> get_eq_table() {
        std::array<uint16_t, 24> a;
        a[0] = col1(table[0]) == col2(table[0]);
        a[1] = col2(table[0]) == col3(table[0]);
        a[2] = col3(table[0]) == col4(table[0]);

        a[3] = col1(table[1]) == col2(table[1]);
        a[4] = col2(table[1]) == col3(table[1]);
        a[5] = col3(table[1]) == col4(table[1]);

        a[6] = col1(table[2]) == col2(table[2]);
        a[7] = col2(table[2]) == col3(table[2]);
        a[8] = col3(table[2]) == col4(table[2]);

        a[9 ] = col1(table[3]) == col2(table[3]);
        a[10] = col2(table[3]) == col3(table[3]);
        a[11] = col3(table[3]) == col4(table[3]);

        a[12] = col1(table[0]) == col1[table[1]];
        a[13] = col1(table[1]) == col1[table[2]];
        a[14] = col1(table[2]) == col1[table[3]];

        a[15] = col2(table[0]) == col2[table[1]];
        a[16] = col2(table[1]) == col2[table[2]];
        a[17] = col2(table[2]) == col2[table[3]];

        a[18] = col3(table[0]) == col3[table[1]];
        a[19] = col3(table[1]) == col3[table[2]];
        a[20] = col3(table[2]) == col3[table[3]];

        a[21] = col4(table[0]) == col4[table[1]];
        a[22] = col4(table[1]) == col4[table[2]];
        a[23] = col4(table[2]) == col4[table[3]];
        return a;
    }
    inline double get_empty_cells_share() {
        int32_t cnt = col1(table[0]) + col2(table[0]) + col3(table[0]) + col4(table[0]);
        cnt += col1(table[1]) + col2(table[1]) + col3(table[1]) + col4(table[1]);
        cnt += col1(table[2]) + col2(table[2]) + col3(table[2]) + col4(table[2]);
        cnt += col1(table[3]) + col2(table[3]) + col3(table[3]) + col4(table[3]);
        return static_cast<double>(cnt) / 16.;
    }
    bool random_place() {
        std::vector<std::pair<int32_t, int32_t>> zero_coords;
        zero_coords.reserve(16);
        if (col1(table[0]) == 0) zero_coords.push_back({0, 0});
        if (col2(table[0]) == 0) zero_coords.push_back({0, 1});
        if (col3(table[0]) == 0) zero_coords.push_back({0, 2});
        if (col4(table[0]) == 0) zero_coords.push_back({0, 3});

        if (col1(table[1]) == 0) zero_coords.push_back({1, 0});
        if (col2(table[1]) == 0) zero_coords.push_back({1, 1});
        if (col3(table[1]) == 0) zero_coords.push_back({1, 2});
        if (col4(table[1]) == 0) zero_coords.push_back({1, 3});

        if (col1(table[2]) == 0) zero_coords.push_back({2, 0});
        if (col2(table[2]) == 0) zero_coords.push_back({2, 1});
        if (col3(table[2]) == 0) zero_coords.push_back({2, 2});
        if (col4(table[2]) == 0) zero_coords.push_back({2, 3});

        if (col1(table[3]) == 0) zero_coords.push_back({3, 0});
        if (col2(table[3]) == 0) zero_coords.push_back({3, 1});
        if (col3(table[3]) == 0) zero_coords.push_back({3, 2});
        if (col4(table[3]) == 0) zero_coords.push_back({3, 3});
        if (zero_coords.size() == 0) return false
        std::uniform_int_distribution dev(0, static_cast<int32_t>(zero_coords.size()) - 1);
        int32_t cord_id = dev(rng());
        int32_t numb = (dev_numb(rng()) == 1 ? 1 : 2);
        int32_t row_id = zero_coords[cord_id].first;
        int32_t col_id = zero_coords[cord_id].second;

        table[row_id] += numb << (12 - 4 * col_id);
        return true;
    }
    int32_t get_score() {
        int32_t sum = 0;
        for (int32_t row_id = 0; row_id < 4; ++row_id) {
            int32_t c1 = col1(table[i]);
            int32_t c2 = col2(table[i]);
            int32_t c3 = col3(table[i]);
            int32_t c4 = col4(table[i]);
            sum += std::max(c1 - 1, 0) * (1 << c1);
            sum += std::max(c2 - 1, 0) * (1 << c2);
            sum += std::max(c3 - 1, 0) * (1 << c3);
            sum += std::max(c4 - 1, 0) * (1 << c4);
        }
        return sum;
    }
    std::array<std::array<int32_t, 4>, 4> get_2d_table() {
        std::array<std::array<int32_t, 4>, 4> a;
        a[0][0] = col1(table[0]);
        a[0][1] = col2(table[0]);
        a[0][2] = col3(table[0]);
        a[0][3] = col4(table[0]);

        a[1][0] = col1(table[1]);
        a[1][1] = col2(table[1]);
        a[1][2] = col3(table[1]);
        a[1][3] = col4(table[1]);
        
        a[2][0] = col1(table[2]);
        a[2][1] = col2(table[2]);
        a[2][2] = col3(table[2]);
        a[2][3] = col4(table[2]);
        
        a[3][0] = col1(table[3]);
        a[3][1] = col2(table[3]);
        a[3][2] = col3(table[3]);
        a[3][3] = col4(table[3]);
        return a;
    }
    bool can_move_right() {
        
    }
};

class Game {
private:
    ptrdiff_t n;
    Table table;
    bool game_over = false;
public:
    Game(ptrdiff_t n) : n(n), table(n) {
        table.random_place();
        table.random_place();
    }
    std::array<bool, 4> get_valid_moves() {
        return {table.can_move_right(), table.can_move_up(), table.can_move_left(), table.can_move_down()};
    }
    bool make_move(int32_t dir) {
        if (!table.can_move()) {
            game_over = true;
            return false;
        }
        return table.make_move(dir);
    }
    std::vector<int32_t> get_table() {
        return table.get_table();
    }
    std::vector<int32_t> get_eq_list() {
        return table.get_eq_list();
    }
    double get_empty_cells_share() {
        return table.get_empty_cells_share();
    }
    int32_t get_score() {
        return table.get_score();
    }
    bool is_game_over() {
        return game_over;
    }
    std::vector<int32_t> get_dif_table() {
        return table.get_dif_table();
    }
    std::vector<std::vector<int8_t>> get_2d_table() {
        return table.get_2d_table();
    }
};
// g++ -O3 -Wall -shared -std=c++11 -fPIC $(python3 -m pybind11 --includes) ./cpp_game/table.cpp -o cpp_2048$(python3-config --extension-suffix)
PYBIND11_MODULE(cpp_2048, m) {
    py::class_<Game>(m, "Game")
    .def(py::init<ptrdiff_t>())
    .def("get_table", &Game::get_table)
    .def("get_valid_moves", &Game::get_valid_moves)
    .def("make_move", &Game::make_move)
    .def("get_eq_list", &Game::get_eq_list)
    .def("get_empty_cells_share", &Game::get_empty_cells_share)
    .def("get_score", &Game::get_score)
    .def("is_game_over", &Game::is_game_over)
    .def("get_dif_table", &Game::get_dif_table)
    .def("get_2d_table", &Game::get_2d_table);
}
