//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/signalslotdialog_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/signalslotdialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/signalslotdialog_p.h>
#include <QtDesigner/private/metadatabase_p.h>
#include <QtDesigner/private/widgetdatabase_p.h>
#include <QtDesigner/private/qdesigner_formwindowcommand_p.h>
#include <QtDesigner/private/iconloader_p.h>
#include <QtDesigner/membersheet.h>
#include <QtDesigner/qextensionmanager.h>
#include <QtDesigner/abstractformeditor.h>
#include <QtDesigner/abstractformwindow.h>
#include <QtDesigner/abstractwidgetfactory.h>
#include <QtDesigner/private/abstractdialoggui_p.h>
#include <QtGui/qstandarditemmodel.h>
#include <QtGui/qvalidator.h>
#include <QtWidgets/qstyleditemdelegate.h>
#include <QtWidgets/qlineedit.h>
#include <QtWidgets/qapplication.h>
#include <QtWidgets/qmessagebox.h>
#include <QtCore/qregularexpression.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/shared/signalslotdialog.cpp, line 153, as _ZN18qdesigner_internal20SignalSlotDialogData5clearEv
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void SignalSlotDialogData::clear()
{
    m_existingMethods.clear();
    m_fakeMethods.clear();
}
}  // namespace qdesigner_internal
//  -----------------------------------------------------------------------

//  void qdesigner_internal::SignalSlotDialogData::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20SignalSlotDialogData5clearEv(
    qdesigner_internal::SignalSlotDialogData *self) {
  self->clear();
}

//  qdesigner_internal::SignalSlotDialogData::~SignalSlotDialogData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20SignalSlotDialogDataD1Ev(
    qdesigner_internal::SignalSlotDialogData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  qdesigner_internal::SignalSlotDialogData::SignalSlotDialogData()
extern "C" Q_DECL_EXPORT
qdesigner_internal::SignalSlotDialogData *ritual_ZN18qdesigner_internal20SignalSlotDialogDataC1Ev() {
  return new qdesigner_internal::SignalSlotDialogData();
}

//  qdesigner_internal::SignalSlotDialogData::SignalSlotDialogData(const
//      qdesigner_internal::SignalSlotDialogData &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::SignalSlotDialogData *ritual_ZN18qdesigner_internal20SignalSlotDialogDataC1ERKS0_(
    const qdesigner_internal::SignalSlotDialogData *other) {
  return new qdesigner_internal::SignalSlotDialogData(*other);
}

//  reads the data member QStringList
//      qdesigner_internal::SignalSlotDialogData::m_existingMethods
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18qdesigner_internal20SignalSlotDialogData17m_existingMethods(
    qdesigner_internal::SignalSlotDialogData *self) {
  return &self->m_existingMethods;
}

//  writes the data member QStringList
//      qdesigner_internal::SignalSlotDialogData::m_existingMethods
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20SignalSlotDialogData17m_existingMethods(
    qdesigner_internal::SignalSlotDialogData *self,
    const QList<QString> *value) {
  self->m_existingMethods = *value;
}

//  reads the data member QStringList
//      qdesigner_internal::SignalSlotDialogData::m_fakeMethods
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18qdesigner_internal20SignalSlotDialogData13m_fakeMethods(
    qdesigner_internal::SignalSlotDialogData *self) {
  return &self->m_fakeMethods;
}

//  writes the data member QStringList
//      qdesigner_internal::SignalSlotDialogData::m_fakeMethods
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20SignalSlotDialogData13m_fakeMethods(
    qdesigner_internal::SignalSlotDialogData *self,
    const QList<QString> *value) {
  self->m_fakeMethods = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::SignalSlotDialogData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_SignalSlotDialogData() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::SignalSlotDialogData>());
}
