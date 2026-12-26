//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: Qt's 'Then::body' copied by hand,
//  and ritual_cute_then_body, for Then.body.
//  Edited by hand on 2026-12-26 (the ledger's P353): the destructor.
#include <QtCore/private/qglobal_p.h>
#include <QtTaskTree/qconditional.h>
#include <QtTaskTree/QtTaskTree>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtTaskTree/qconditional.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qttasktree/src/tasktree/qconditional.cpp, line 207, as local:qconditional.cpp:ThenPrivate
namespace QtTaskTree {
class ThenPrivate : public QSharedData
{
public:
    ThenPrivate(const Group &body) : m_body(body) {}
    Group m_body;
};
}  // namespace QtTaskTree

//  from ../qttasktree/src/tasktree/qconditional.cpp, line 351, as _ZN10QtTaskTree4ThenaSERKS0_
namespace QtTaskTree {
inline Then &Then::operator=(const Then &other) = default;
}  // namespace QtTaskTree
//  from ../qttasktree/src/tasktree/qconditional.cpp, line 231, as
//  _ZNK10QtTaskTree4Then4bodyEv, copied by hand on 2026-12-06: the copy
//  RitualGenerator made was refused, ThenPrivate being incomplete where the
//  compiler read it; here it follows the copy of ThenPrivate above, which
//  holds what it reads.
namespace QtTaskTree {
inline Group Then::body() const { return d->m_body; }
}  // namespace QtTaskTree
//  -----------------------------------------------------------------------

//  QtTaskTree::Then::Then(const GroupItems &children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Then *ritual_ZN10QtTaskTree4ThenC1ERK5QListINS_9GroupItemEE(
    const QtTaskTree::GroupItems *children) {
  return new QtTaskTree::Then(*children);
}

//  QtTaskTree::Then::Then(std::initializer_list<GroupItem> children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Then *ritual_ZN10QtTaskTree4ThenC1ESt16initializer_listINS_9GroupItemEE(
    const std::initializer_list<QtTaskTree::GroupItem> *children) {
  return new QtTaskTree::Then(*children);
}

//  QtTaskTree::Then::Then(const Then &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Then *ritual_ZN10QtTaskTree4ThenC1ERKS0_(
    const QtTaskTree::Then *other) {
  return new QtTaskTree::Then(*other);
}

//  Then &QtTaskTree::Then::operator=(const Then &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Then *ritual_ZN10QtTaskTree4ThenaSERKS0_(
    QtTaskTree::Then *self,
    const QtTaskTree::Then *other) {
  return &(self->operator=(*other));
}

//  QtTaskTree::Then::Then(Then &&other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Then *ritual_ZN10QtTaskTree4ThenC1EOS0_(
    QtTaskTree::Then *other) {
  return new QtTaskTree::Then(std::move(*other));
}

//  void QtTaskTree::Then::swap(Then &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree4Then4swapERS0_(
    QtTaskTree::Then *self,
    QtTaskTree::Then *other) {
  self->swap(*other);
}

//  Group QtTaskTree::Then::body() const, written by hand on 2026-12-06, for
//  Then.body: Qt's library has no name for it, so the copy of Qt's code
//  above is called. Gives a copy made with 'new', which Python owns and
//  removes by Group's destructor.
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_cute_then_body(
    const QtTaskTree::Then *self) {
  return new QtTaskTree::Group(self->body());
}

//  QtTaskTree::Then::~Then(), which Qt declares by a macro. By hand on
//      2026-12-26 (the ledger's P353), so that Python can own one.
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree4ThenD1Ev(
    QtTaskTree::Then *self) {
  delete self;
}
