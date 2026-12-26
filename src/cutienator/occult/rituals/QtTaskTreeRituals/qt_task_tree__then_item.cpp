//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost, save
//  the copies of Qt's ConditionData and ThenItemPrivate,
//  ritual_cute_then_item_condition_count,
//  ritual_cute_then_item_condition_at and ritual_cute_then_item_body_at,
//  for ThenItem.conditions, written by hand on 2026-12-06 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
//  Edited by hand on 2026-12-26 (the ledger's P353): the destructor.
#include <QtTaskTree/qconditional.h>
#include <QtTaskTree/qtasktree.h>
#include <optional>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source by hand on 2026-12-06, because Qt's library carries
//  it under no name and its header names the classes only.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of the file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each class is as Qt wrote it.

//  from ../qttasktree/src/tasktree/qconditional.cpp, line 233
namespace QtTaskTree {
class ConditionData final
{
public:
    std::optional<ExecutableItem> m_condition = std::nullopt;
    Group m_body;
};
}  // namespace QtTaskTree

//  from ../qttasktree/src/tasktree/qconditional.cpp, line 267
namespace QtTaskTree {
class ThenItemPrivate : public QSharedData
{
public:
    ThenItemPrivate(const QList<ConditionData> &conditions) : m_conditions(conditions) {}
    QList<ConditionData> m_conditions;
};
}  // namespace QtTaskTree
//  -----------------------------------------------------------------------

//  ExecutableItem QtTaskTree::ThenItem::operator ExecutableItem() const
extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutableItem *ritual_ZNK10QtTaskTree8ThenItemcvNS_14ExecutableItemEEv(
    const QtTaskTree::ThenItem *self) {
  return new QtTaskTree::ExecutableItem(
      self->operator QtTaskTree::ExecutableItem());
}

//  QtTaskTree::ThenItem::ThenItem(const ThenItem &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ThenItem *ritual_ZN10QtTaskTree8ThenItemC1ERKS0_(
    const QtTaskTree::ThenItem *other) {
  return new QtTaskTree::ThenItem(*other);
}

//  QtTaskTree::ThenItem::ThenItem(ThenItem &&other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ThenItem *ritual_ZN10QtTaskTree8ThenItemC1EOS0_(
    QtTaskTree::ThenItem *other) {
  return new QtTaskTree::ThenItem(std::move(*other));
}

//  ThenItem &QtTaskTree::ThenItem::operator=(ThenItem &&other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ThenItem *ritual_ZN10QtTaskTree8ThenItemaSEOS0_(
    QtTaskTree::ThenItem *self,
    QtTaskTree::ThenItem *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QtTaskTree::ThenItem::swap(ThenItem &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree8ThenItem4swapERS0_(
    QtTaskTree::ThenItem *self,
    QtTaskTree::ThenItem *other) {
  self->swap(*other);
}

//  ElseItem operator>>(const ThenItem &thenItem, const Else &elseItem)
extern "C" Q_DECL_EXPORT
QtTaskTree::ElseItem *ritual_ZN10QtTaskTreersERKNS_8ThenItemERKNS_4ElseE(
    const QtTaskTree::ThenItem *thenItem,
    const QtTaskTree::Else *elseItem) {
  return new QtTaskTree::ElseItem(operator>>(*thenItem, *elseItem));
}

//  ElseIfItem operator>>(const ThenItem &thenItem, const ElseIf &elseIfItem)
extern "C" Q_DECL_EXPORT
QtTaskTree::ElseIfItem *ritual_ZN10QtTaskTreersERKNS_8ThenItemERKNS_6ElseIfE(
    const QtTaskTree::ThenItem *thenItem,
    const QtTaskTree::ElseIf *elseIfItem) {
  return new QtTaskTree::ElseIfItem(operator>>(*thenItem, *elseIfItem));
}

//  Added by hand on 2026-12-06, for ThenItem.conditions: Qt's
//  'QList<ConditionData> QtTaskTree::ThenItem::conditions() const' is
//  private, Qt's library carries it under no name, and ConditionData,
//  the type of its list, is a class of Qt's .cpp file that Qt's header
//  only names: a ritual returning the list cannot be written. Qt's
//  function gives 'd->m_conditions', so these three read that list as
//  it gives it: its count, and for one place the condition (a copy Python
//  owns, or nullptr where the std::optional holds none) and the body (a
//  copy Python owns). A ThenItem never changes its list once
//  made, so the three calls read the same list.
extern "C" Q_DECL_EXPORT
long long ritual_cute_then_item_condition_count(
    const QtTaskTree::ThenItem *self) {
  return static_cast<long long>(self->d->m_conditions.size());
}

extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutableItem *ritual_cute_then_item_condition_at(
    const QtTaskTree::ThenItem *self,
    long long index) {
  const QtTaskTree::ConditionData &condition =
      self->d->m_conditions.at(static_cast<qsizetype>(index));
  if (!condition.m_condition)
    return nullptr;
  return new QtTaskTree::ExecutableItem(*condition.m_condition);
}

extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_cute_then_item_body_at(
    const QtTaskTree::ThenItem *self,
    long long index) {
  return new QtTaskTree::Group(
      self->d->m_conditions.at(static_cast<qsizetype>(index)).m_body);
}

//  QtTaskTree::ThenItem::~ThenItem(), which Qt declares by a macro. By hand on
//      2026-12-26 (the ledger's P353), so that Python can own one.
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree8ThenItemD1Ev(
    QtTaskTree::ThenItem *self) {
  delete self;
}
