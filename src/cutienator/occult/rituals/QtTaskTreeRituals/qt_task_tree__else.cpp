//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qconditional.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: Qt's 'Else::body' copied by hand,
//  and ritual_cute_else_body, for Else.body.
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

//  from ../qttasktree/src/tasktree/qconditional.cpp, line 166, as local:qconditional.cpp:ElsePrivate
namespace QtTaskTree {
class ElsePrivate : public QSharedData
{
public:
    ElsePrivate(const Group &body) : m_body(body) {}
    Group m_body;
};
}  // namespace QtTaskTree

//  from ../qttasktree/src/tasktree/qconditional.cpp, line 346, as _ZN10QtTaskTree4ElseaSERKS0_
namespace QtTaskTree {
inline Else &Else::operator=(const Else &other) = default;
}  // namespace QtTaskTree
//  from ../qttasktree/src/tasktree/qconditional.cpp, line 191, as
//  _ZNK10QtTaskTree4Else4bodyEv, copied by hand on 2026-12-06: the copy
//  RitualGenerator made was refused, ElsePrivate being incomplete where the
//  compiler read it; here it follows the copy of ElsePrivate above, which
//  holds what it reads.
namespace QtTaskTree {
inline Group Else::body() const { return d->m_body; }
}  // namespace QtTaskTree
//  -----------------------------------------------------------------------

//  QtTaskTree::Else::Else(const GroupItems &children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Else *ritual_ZN10QtTaskTree4ElseC1ERK5QListINS_9GroupItemEE(
    const QtTaskTree::GroupItems *children) {
  return new QtTaskTree::Else(*children);
}

//  QtTaskTree::Else::Else(std::initializer_list<GroupItem> children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Else *ritual_ZN10QtTaskTree4ElseC1ESt16initializer_listINS_9GroupItemEE(
    const std::initializer_list<QtTaskTree::GroupItem> *children) {
  return new QtTaskTree::Else(*children);
}

//  QtTaskTree::Else::Else(const Else &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Else *ritual_ZN10QtTaskTree4ElseC1ERKS0_(
    const QtTaskTree::Else *other) {
  return new QtTaskTree::Else(*other);
}

//  Else &QtTaskTree::Else::operator=(const Else &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Else *ritual_ZN10QtTaskTree4ElseaSERKS0_(
    QtTaskTree::Else *self,
    const QtTaskTree::Else *other) {
  return &(self->operator=(*other));
}

//  QtTaskTree::Else::Else(Else &&other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Else *ritual_ZN10QtTaskTree4ElseC1EOS0_(
    QtTaskTree::Else *other) {
  return new QtTaskTree::Else(std::move(*other));
}

//  void QtTaskTree::Else::swap(Else &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree4Else4swapERS0_(
    QtTaskTree::Else *self,
    QtTaskTree::Else *other) {
  self->swap(*other);
}

//  Group QtTaskTree::Else::body() const, written by hand on 2026-12-06, for
//  Else.body: Qt's library has no name for it, so the copy of Qt's code
//  above is called. Gives a copy made with 'new', which Python owns and
//  removes by Group's destructor.
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_cute_else_body(
    const QtTaskTree::Else *self) {
  return new QtTaskTree::Group(self->body());
}

//  QtTaskTree::Else::~Else(), which Qt declares by a macro. By hand on
//      2026-12-26 (the ledger's P353), so that Python can own one.
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree4ElseD1Ev(
    QtTaskTree::Else *self) {
  delete self;
}
