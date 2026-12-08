//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/newactiondialog_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/newactiondialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/newactiondialog_p.h>
#include <QtDesigner/private/richtexteditor_p.h>
#include <QtDesigner/private/actioneditor_p.h>
#include <QtDesigner/private/formwindowbase_p.h>
#include <QtDesigner/private/qdesigner_utils_p.h>
#include <QtDesigner/private/iconloader_p.h>
#include <QtDesigner/abstractformwindow.h>
#include <QtDesigner/abstractformeditor.h>
#include <QtCore/QMetaEnum>
#include <QtWidgets/qpushbutton.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/shared/newactiondialog.cpp, line 25, as _ZNK18qdesigner_internal10ActionData7compareERKS0_
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline unsigned ActionData::compare(const ActionData &rhs) const
{
    unsigned rc = 0;
    if (text != rhs.text)
        rc |= TextChanged;
    if (name != rhs.name)
        rc |= NameChanged;
    if (toolTip != rhs.toolTip)
        rc |= ToolTipChanged ;
    if (icon != rhs.icon)
        rc |= IconChanged ;
    if (checkable != rhs.checkable)
        rc |= CheckableChanged;
    if (keysequence != rhs.keysequence)
        rc |= KeysequenceChanged ;
    if (menuRole.value != rhs.menuRole.value)
        rc |= MenuRoleChanged ;
    return rc;
}
}  // namespace qdesigner_internal
//  -----------------------------------------------------------------------

//  unsigned int qdesigner_internal::ActionData::compare(const ActionData
//      &rhs) const
extern "C" Q_DECL_EXPORT
unsigned int ritual_ZNK18qdesigner_internal10ActionData7compareERKS0_(
    const qdesigner_internal::ActionData *self,
    const qdesigner_internal::ActionData *rhs) {
  return self->compare(*rhs);
}

//  bool operator==(const ActionData &lhs, const ActionData &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_10ActionDataES2_(
    const qdesigner_internal::ActionData *lhs,
    const qdesigner_internal::ActionData *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const ActionData &lhs, const ActionData &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_10ActionDataES2_(
    const qdesigner_internal::ActionData *lhs,
    const qdesigner_internal::ActionData *rhs) {
  return operator!=(*lhs, *rhs);
}

//  qdesigner_internal::ActionData::~ActionData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal10ActionDataD1Ev(
    qdesigner_internal::ActionData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtDesigner/private/qdesigner_utils_p.h>

//  qdesigner_internal::ActionData::ActionData()
extern "C" Q_DECL_EXPORT
qdesigner_internal::ActionData *ritual_ZN18qdesigner_internal10ActionDataC1Ev() {
  return new qdesigner_internal::ActionData();
}

//  qdesigner_internal::ActionData::ActionData(const
//      qdesigner_internal::ActionData &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ActionData *ritual_ZN18qdesigner_internal10ActionDataC1ERKS0_(
    const qdesigner_internal::ActionData *other) {
  return new qdesigner_internal::ActionData(*other);
}

//  reads the data member QString qdesigner_internal::ActionData::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal10ActionData4text(
    qdesigner_internal::ActionData *self) {
  return new QString(self->text);
}

//  writes the data member QString qdesigner_internal::ActionData::text
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10ActionData4text(
    qdesigner_internal::ActionData *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QString qdesigner_internal::ActionData::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal10ActionData4name(
    qdesigner_internal::ActionData *self) {
  return new QString(self->name);
}

//  writes the data member QString qdesigner_internal::ActionData::name
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10ActionData4name(
    qdesigner_internal::ActionData *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString qdesigner_internal::ActionData::toolTip
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal10ActionData7toolTip(
    qdesigner_internal::ActionData *self) {
  return new QString(self->toolTip);
}

//  writes the data member QString qdesigner_internal::ActionData::toolTip
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10ActionData7toolTip(
    qdesigner_internal::ActionData *self,
    const QString *value) {
  self->toolTip = *value;
}

//  reads the data member PropertySheetIconValue
//      qdesigner_internal::ActionData::icon
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetIconValue *ritual_get_18qdesigner_internal10ActionData4icon(
    qdesigner_internal::ActionData *self) {
  return &self->icon;
}

//  writes the data member PropertySheetIconValue
//      qdesigner_internal::ActionData::icon
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10ActionData4icon(
    qdesigner_internal::ActionData *self,
    const qdesigner_internal::PropertySheetIconValue *value) {
  self->icon = *value;
}

//  reads the data member bool qdesigner_internal::ActionData::checkable
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal10ActionData9checkable(
    qdesigner_internal::ActionData *self) {
  return self->checkable;
}

//  writes the data member bool qdesigner_internal::ActionData::checkable
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10ActionData9checkable(
    qdesigner_internal::ActionData *self,
    bool value) {
  self->checkable = value;
}

//  reads the data member PropertySheetKeySequenceValue
//      qdesigner_internal::ActionData::keysequence
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetKeySequenceValue *ritual_get_18qdesigner_internal10ActionData11keysequence(
    qdesigner_internal::ActionData *self) {
  return &self->keysequence;
}

//  writes the data member PropertySheetKeySequenceValue
//      qdesigner_internal::ActionData::keysequence
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10ActionData11keysequence(
    qdesigner_internal::ActionData *self,
    const qdesigner_internal::PropertySheetKeySequenceValue *value) {
  self->keysequence = *value;
}

//  reads the data member PropertySheetFlagValue
//      qdesigner_internal::ActionData::menuRole
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetFlagValue *ritual_get_18qdesigner_internal10ActionData8menuRole(
    qdesigner_internal::ActionData *self) {
  return &self->menuRole;
}

//  writes the data member PropertySheetFlagValue
//      qdesigner_internal::ActionData::menuRole
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal10ActionData8menuRole(
    qdesigner_internal::ActionData *self,
    const qdesigner_internal::PropertySheetFlagValue *value) {
  self->menuRole = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  Kept by hand, 2026-12-08: not on Windows, whose linker refused
//  this QMetaType (four horsemen 47950941158): it needs what Qt's
//  library there does not export.
#if !defined(Q_OS_WIN)
//  the QMetaType of qdesigner_internal::ActionData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ActionData() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ActionData>());
}
#endif  // !defined(Q_OS_WIN)
