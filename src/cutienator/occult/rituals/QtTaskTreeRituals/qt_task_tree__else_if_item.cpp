//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost, save
//  the copies of Qt's ConditionData, ElseIfItemPrivate,
//  ElseIfItem::conditions and ElseIfItem::nextCondition,
//  ritual_cute_else_if_item_conditions,
//  ritual_cute_else_if_item_conditions_size,
//  ritual_cute_else_if_item_condition_at,
//  ritual_cute_else_if_item_body_at,
//  ritual_cute_else_if_item_conditions_drop and
//  ritual_cute_else_if_item_next_condition, written by hand on 2026-12-06
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-26 (the ledger's P353): the destructor.
#include <QtTaskTree/qconditional.h>
#include <QtTaskTree/qtasktree.h>
#include <QtCore/QList>
#include <optional>

//  Qt's own code, from here to the line of dashes: taken from Qt's
//  source by hand on 2026-12-06, because Qt's library carries
//  'ElseIfItem::conditions' and 'ElseIfItem::nextCondition' under no name
//  (they are private and not exported), and the classes they read stand
//  in Qt's .cpp file alone.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each is as Qt wrote it, its lines broken to fit, with the word
//  'inline' put before a function where Qt did not write it.

//  from ../qttasktree/src/tasktree/qconditional.cpp, line 233
namespace QtTaskTree {
class ConditionData final
{
public:
    std::optional<ExecutableItem> m_condition = std::nullopt;
    Group m_body;
};
}  // namespace QtTaskTree

//  from ../qttasktree/src/tasktree/qconditional.cpp, line 308
namespace QtTaskTree {
class ElseIfItemPrivate : public QSharedData
{
public:
    ElseIfItemPrivate(const QList<ConditionData> &conditions,
                      const ExecutableItem &nextCondition)
        : m_conditions(conditions)
        , m_nextCondition(nextCondition)
    {}
    QList<ConditionData> m_conditions;
    ExecutableItem m_nextCondition;
};
}  // namespace QtTaskTree

//  from ../qttasktree/src/tasktree/qconditional.cpp, lines 322 and 324
namespace QtTaskTree {
inline QList<ConditionData> ElseIfItem::conditions() const
{ return d->m_conditions; }

inline ExecutableItem ElseIfItem::nextCondition() const
{ return d->m_nextCondition; }
}  // namespace QtTaskTree
//  -----------------------------------------------------------------------

//  QtTaskTree::ElseIfItem::ElseIfItem(const ElseIfItem &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ElseIfItem *ritual_ZN10QtTaskTree10ElseIfItemC1ERKS0_(
    const QtTaskTree::ElseIfItem *other) {
  return new QtTaskTree::ElseIfItem(*other);
}

//  QtTaskTree::ElseIfItem::ElseIfItem(ElseIfItem &&other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ElseIfItem *ritual_ZN10QtTaskTree10ElseIfItemC1EOS0_(
    QtTaskTree::ElseIfItem *other) {
  return new QtTaskTree::ElseIfItem(std::move(*other));
}

//  ElseIfItem &QtTaskTree::ElseIfItem::operator=(ElseIfItem &&other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ElseIfItem *ritual_ZN10QtTaskTree10ElseIfItemaSEOS0_(
    QtTaskTree::ElseIfItem *self,
    QtTaskTree::ElseIfItem *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QtTaskTree::ElseIfItem::swap(ElseIfItem &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree10ElseIfItem4swapERS0_(
    QtTaskTree::ElseIfItem *self,
    QtTaskTree::ElseIfItem *other) {
  self->swap(*other);
}

//  ThenItem operator>>(const ElseIfItem &elseIfItem, const Then &thenItem)
extern "C" Q_DECL_EXPORT
QtTaskTree::ThenItem *ritual_ZN10QtTaskTreersERKNS_10ElseIfItemERKNS_4ThenE(
    const QtTaskTree::ElseIfItem *elseIfItem,
    const QtTaskTree::Then *thenItem) {
  return new QtTaskTree::ThenItem(operator>>(*elseIfItem, *thenItem));
}

//  ExecutableItem QtTaskTree::ElseIfItem::nextCondition() const, written
//  by hand on 2026-12-06: the generated ritual did not compile, as Qt's
//  code of the function reads ElseIfItemPrivate, which stands in Qt's
//  .cpp file alone; the copy of it above makes it compile. Gives a new
//  copy of the condition, which Python owns.
extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutableItem *ritual_cute_else_if_item_next_condition(
    const QtTaskTree::ElseIfItem *self) {
  return new QtTaskTree::ExecutableItem(self->nextCondition());
}

//  QList<ConditionData> QtTaskTree::ElseIfItem::conditions() const,
//  written by hand on 2026-12-06: the compiler refused the generated
//  ritual, which named ConditionData outside its namespace, a class Qt
//  declares in its header and writes in its .cpp file alone (copied
//  above). Gives a new copy of the list, which the three rituals below
//  read, one ConditionData at a time, and the fourth removes: Python has
//  no class for a ConditionData, and takes each as its two members.
extern "C" Q_DECL_EXPORT
QList<QtTaskTree::ConditionData> *ritual_cute_else_if_item_conditions(
    const QtTaskTree::ElseIfItem *self) {
  return new QList<QtTaskTree::ConditionData>(self->conditions());
}

//  Written by hand on 2026-12-06, for ElseIfItem.conditions: how many
//  ConditionData the list ritual_cute_else_if_item_conditions gave holds.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_else_if_item_conditions_size(
    const QList<QtTaskTree::ConditionData> *conditions) {
  return conditions->size();
}

//  Written by hand on 2026-12-06, for ElseIfItem.conditions: a new copy
//  of the condition of the ConditionData at 'i', which Python owns, or
//  nullptr where it holds none (std::nullopt, the else branch).
extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutableItem *ritual_cute_else_if_item_condition_at(
    const QList<QtTaskTree::ConditionData> *conditions, qsizetype i) {
  const std::optional<QtTaskTree::ExecutableItem> &condition =
      conditions->at(i).m_condition;
  if (!condition)
    return nullptr;
  return new QtTaskTree::ExecutableItem(*condition);
}

//  Written by hand on 2026-12-06, for ElseIfItem.conditions: a new copy
//  of the body of the ConditionData at 'i', which Python owns.
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_cute_else_if_item_body_at(
    const QList<QtTaskTree::ConditionData> *conditions, qsizetype i) {
  return new QtTaskTree::Group(conditions->at(i).m_body);
}

//  Written by hand on 2026-12-06, for ElseIfItem.conditions: removes the
//  list ritual_cute_else_if_item_conditions gave, once it is read.
extern "C" Q_DECL_EXPORT
void ritual_cute_else_if_item_conditions_drop(
    QList<QtTaskTree::ConditionData> *conditions) {
  delete conditions;
}

//  QtTaskTree::ElseIfItem::~ElseIfItem(), which Qt declares by a macro. By hand on
//      2026-12-26 (the ledger's P353), so that Python can own one.
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree10ElseIfItemD1Ev(
    QtTaskTree::ElseIfItem *self) {
  delete self;
}
