//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickfontdialogimpl_p
//  _p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuickDialogs2QuickImpl/qtquickdialogs2quickimplexports.h>
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickfontdialogimpl_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickfontdialogimpl_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qfont.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/private/qquickfontdialogimpl_p.h>
#include <QtQuickDialogs2QuickImpl/private/qquickfontdialogimpl_p_p.h>
#include <QtQuickTemplates2/private/qquickdialogbuttonbox_p_p.h>
#include <QtGui/private/qfontdatabase_p.h>
#include <QtCore/QRegularExpression>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickdialogs/quickdialogsquickimpl/qquickfontdialogimpl.cpp, line 822, as _ZN35QQuickFontDialogImplAttachedPrivate18currentFontChangedERK5QFont
inline void QQuickFontDialogImplAttachedPrivate::currentFontChanged(const QFont &font)
{
    auto fontDialogImpl = qobject_cast<QQuickFontDialogImpl *>(parent);

    if (!fontDialogImpl) {
        return;
    }

    fontDialogImpl->setCurrentFont(font);
}
//  -----------------------------------------------------------------------

//  void QQuickFontDialogImplAttachedPrivate::currentFontChanged(const QFont
//      &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QQuickFontDialogImplAttachedPrivate18currentFontChangedERK5QFont(
    QQuickFontDialogImplAttachedPrivate *self,
    const QFont *font) {
  self->currentFontChanged(*font);
}

//  QQuickFontDialogImplAttached
//      *QQuickFontDialogImplAttachedPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickFontDialogImplAttached *ritual_ZN35QQuickFontDialogImplAttachedPrivate6q_funcEv(
    QQuickFontDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  const QQuickFontDialogImplAttached
//      *QQuickFontDialogImplAttachedPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickFontDialogImplAttached *ritual_ZNK35QQuickFontDialogImplAttachedPrivate6q_funcEv(
    const QQuickFontDialogImplAttachedPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  QQuickFontDialogImplAttachedPrivate::QQuickFontDialogImplAttachedPrivate(
//      )
extern "C" Q_DECL_EXPORT
QQuickFontDialogImplAttachedPrivate *ritual_ZN35QQuickFontDialogImplAttachedPrivateC1Ev() {
  return new QQuickFontDialogImplAttachedPrivate();
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/QtQuick>
#include <QtQuick/6.12.0/QtQuick/private/qquicktextedit_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickcheckbox_p.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicktextfield_p.h>

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  reads the data member QPointer<QQuickDialogButtonBox>
//      QQuickFontDialogImplAttachedPrivate::buttonBox
extern "C" Q_DECL_EXPORT
QQuickDialogButtonBox *ritual_get_35QQuickFontDialogImplAttachedPrivate9buttonBox(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->buttonBox).data();
}

//  writes the data member QPointer<QQuickDialogButtonBox>
//      QQuickFontDialogImplAttachedPrivate::buttonBox
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate9buttonBox(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickDialogButtonBox *value) {
  self->buttonBox = QPointer<QQuickDialogButtonBox>(value);
}

//  reads the data member QPointer<QQuickListView>
//      QQuickFontDialogImplAttachedPrivate::familyListView
extern "C" Q_DECL_EXPORT
QQuickListView *ritual_get_35QQuickFontDialogImplAttachedPrivate14familyListView(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->familyListView).data();
}

//  writes the data member QPointer<QQuickListView>
//      QQuickFontDialogImplAttachedPrivate::familyListView
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate14familyListView(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickListView *value) {
  self->familyListView = QPointer<QQuickListView>(value);
}

//  reads the data member QPointer<QQuickListView>
//      QQuickFontDialogImplAttachedPrivate::styleListView
extern "C" Q_DECL_EXPORT
QQuickListView *ritual_get_35QQuickFontDialogImplAttachedPrivate13styleListView(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->styleListView).data();
}

//  writes the data member QPointer<QQuickListView>
//      QQuickFontDialogImplAttachedPrivate::styleListView
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate13styleListView(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickListView *value) {
  self->styleListView = QPointer<QQuickListView>(value);
}

//  reads the data member QPointer<QQuickListView>
//      QQuickFontDialogImplAttachedPrivate::sizeListView
extern "C" Q_DECL_EXPORT
QQuickListView *ritual_get_35QQuickFontDialogImplAttachedPrivate12sizeListView(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->sizeListView).data();
}

//  writes the data member QPointer<QQuickListView>
//      QQuickFontDialogImplAttachedPrivate::sizeListView
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate12sizeListView(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickListView *value) {
  self->sizeListView = QPointer<QQuickListView>(value);
}

//  reads the data member QPointer<QQuickTextEdit>
//      QQuickFontDialogImplAttachedPrivate::sampleEdit
extern "C" Q_DECL_EXPORT
QQuickTextEdit *ritual_get_35QQuickFontDialogImplAttachedPrivate10sampleEdit(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->sampleEdit).data();
}

//  writes the data member QPointer<QQuickTextEdit>
//      QQuickFontDialogImplAttachedPrivate::sampleEdit
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate10sampleEdit(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickTextEdit *value) {
  self->sampleEdit = QPointer<QQuickTextEdit>(value);
}

//  reads the data member QPointer<QQuickComboBox>
//      QQuickFontDialogImplAttachedPrivate::writingSystemComboBox
extern "C" Q_DECL_EXPORT
QQuickComboBox *ritual_get_35QQuickFontDialogImplAttachedPrivate21writingSystemComboBox(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->writingSystemComboBox).data();
}

//  writes the data member QPointer<QQuickComboBox>
//      QQuickFontDialogImplAttachedPrivate::writingSystemComboBox
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate21writingSystemComboBox(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickComboBox *value) {
  self->writingSystemComboBox = QPointer<QQuickComboBox>(value);
}

//  reads the data member QPointer<QQuickCheckBox>
//      QQuickFontDialogImplAttachedPrivate::underlineCheckBox
extern "C" Q_DECL_EXPORT
QQuickCheckBox *ritual_get_35QQuickFontDialogImplAttachedPrivate17underlineCheckBox(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->underlineCheckBox).data();
}

//  writes the data member QPointer<QQuickCheckBox>
//      QQuickFontDialogImplAttachedPrivate::underlineCheckBox
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate17underlineCheckBox(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickCheckBox *value) {
  self->underlineCheckBox = QPointer<QQuickCheckBox>(value);
}

//  reads the data member QPointer<QQuickCheckBox>
//      QQuickFontDialogImplAttachedPrivate::strikeoutCheckBox
extern "C" Q_DECL_EXPORT
QQuickCheckBox *ritual_get_35QQuickFontDialogImplAttachedPrivate17strikeoutCheckBox(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->strikeoutCheckBox).data();
}

//  writes the data member QPointer<QQuickCheckBox>
//      QQuickFontDialogImplAttachedPrivate::strikeoutCheckBox
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate17strikeoutCheckBox(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickCheckBox *value) {
  self->strikeoutCheckBox = QPointer<QQuickCheckBox>(value);
}

//  reads the data member QPointer<QQuickTextField>
//      QQuickFontDialogImplAttachedPrivate::familyEdit
extern "C" Q_DECL_EXPORT
QQuickTextField *ritual_get_35QQuickFontDialogImplAttachedPrivate10familyEdit(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->familyEdit).data();
}

//  writes the data member QPointer<QQuickTextField>
//      QQuickFontDialogImplAttachedPrivate::familyEdit
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate10familyEdit(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickTextField *value) {
  self->familyEdit = QPointer<QQuickTextField>(value);
}

//  reads the data member QPointer<QQuickTextField>
//      QQuickFontDialogImplAttachedPrivate::styleEdit
extern "C" Q_DECL_EXPORT
QQuickTextField *ritual_get_35QQuickFontDialogImplAttachedPrivate9styleEdit(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->styleEdit).data();
}

//  writes the data member QPointer<QQuickTextField>
//      QQuickFontDialogImplAttachedPrivate::styleEdit
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate9styleEdit(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickTextField *value) {
  self->styleEdit = QPointer<QQuickTextField>(value);
}

//  reads the data member QPointer<QQuickTextField>
//      QQuickFontDialogImplAttachedPrivate::sizeEdit
extern "C" Q_DECL_EXPORT
QQuickTextField *ritual_get_35QQuickFontDialogImplAttachedPrivate8sizeEdit(
    QQuickFontDialogImplAttachedPrivate *self) {
  return (self->sizeEdit).data();
}

//  writes the data member QPointer<QQuickTextField>
//      QQuickFontDialogImplAttachedPrivate::sizeEdit
extern "C" Q_DECL_EXPORT
void ritual_set_35QQuickFontDialogImplAttachedPrivate8sizeEdit(
    QQuickFontDialogImplAttachedPrivate *self,
    QQuickTextField *value) {
  self->sizeEdit = QPointer<QQuickTextField>(value);
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)
