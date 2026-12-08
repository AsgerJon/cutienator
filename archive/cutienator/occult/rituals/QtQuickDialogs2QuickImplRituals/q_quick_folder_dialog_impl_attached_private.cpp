//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickfolderdialogimpl
//  _p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuickDialogs2QuickImpl/qtquickdialogs2quickimplexports.h>
#include <QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)
#include <QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/private/qquickfolderdialogimpl_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/private/qquickfolderdialogimpl_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/private/qquickfolderdialogimpl_p.h>
#include <QtQuickDialogs2QuickImpl/private/qquickfolderdialogimpl_p_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtQuickTemplates2/private/qquickdialogbuttonbox_p_p.h>
#include <QtQuickDialogs2QuickImpl/private/qquickfiledialogdelegate_p.h>
#include <QtQuickDialogs2QuickImpl/private/qquickfolderbreadcrumbbar_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickdialogs/quickdialogsquickimpl/qquickfolderdialogimpl.cpp, line 315, as _ZN37QQuickFolderDialogImplAttachedPrivate39folderDialogListViewCurrentIndexChangedEv
inline void QQuickFolderDialogImplAttachedPrivate::folderDialogListViewCurrentIndexChanged()
{
    auto folderDialogImpl = qobject_cast<QQuickFolderDialogImpl*>(parent);
    if (!folderDialogImpl)
        return;

    auto folderDialogDelegate = qobject_cast<QQuickFileDialogDelegate*>(folderDialogListView->currentItem());
    if (!folderDialogDelegate)
        return;

    folderDialogImpl->setSelectedFolder(folderDialogDelegate->file());
}
//  -----------------------------------------------------------------------

//  A QQuickFolderDialogImplAttachedPrivate that Python can take functions over in. Every QQuickFolderDialogImplAttachedPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickFolderDialogImplAttachedPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickFolderDialogImplAttachedPrivate : public QQuickFolderDialogImplAttachedPrivate {
public:
  using QQuickFolderDialogImplAttachedPrivate::QQuickFolderDialogImplAttachedPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickFolderDialogImplAttachedPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickFolderDialogImplAttachedPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickFolderDialogImplAttached
//      *QQuickFolderDialogImplAttachedPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickFolderDialogImplAttached *ritual_ZN37QQuickFolderDialogImplAttachedPrivate6q_funcEv(
    QQuickFolderDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  const QQuickFolderDialogImplAttached
//      *QQuickFolderDialogImplAttachedPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickFolderDialogImplAttached *ritual_ZNK37QQuickFolderDialogImplAttachedPrivate6q_funcEv(
    const QQuickFolderDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  void QQuickFolderDialogImplAttachedPrivate::folderDialogListViewCurrentIn
//      dexChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN37QQuickFolderDialogImplAttachedPrivate39folderDialogListViewCurrentIndexChangedEv(
    QQuickFolderDialogImplAttachedPrivate *self) {
  self->folderDialogListViewCurrentIndexChanged();
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  QQuickFolderDialogImplAttachedPrivate::QQuickFolderDialogImplAttachedPriv
//      ate()
extern "C" Q_DECL_EXPORT
QQuickFolderDialogImplAttachedPrivate *ritual_ZN37QQuickFolderDialogImplAttachedPrivateC1Ev() {
  return new CuteQQuickFolderDialogImplAttachedPrivate();
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  reads the data member QPointer<QQuickListView>
//      QQuickFolderDialogImplAttachedPrivate::folderDialogListView
extern "C" Q_DECL_EXPORT
QQuickListView *ritual_get_37QQuickFolderDialogImplAttachedPrivate20folderDialogListView(
    QQuickFolderDialogImplAttachedPrivate *self) {
  return (self->folderDialogListView).data();
}

//  writes the data member QPointer<QQuickListView>
//      QQuickFolderDialogImplAttachedPrivate::folderDialogListView
extern "C" Q_DECL_EXPORT
void ritual_set_37QQuickFolderDialogImplAttachedPrivate20folderDialogListView(
    QQuickFolderDialogImplAttachedPrivate *self,
    QQuickListView *value) {
  self->folderDialogListView = QPointer<QQuickListView>(value);
}

//  reads the data member QPointer<QQuickFolderBreadcrumbBar>
//      QQuickFolderDialogImplAttachedPrivate::breadcrumbBar
extern "C" Q_DECL_EXPORT
QQuickFolderBreadcrumbBar *ritual_get_37QQuickFolderDialogImplAttachedPrivate13breadcrumbBar(
    QQuickFolderDialogImplAttachedPrivate *self) {
  return (self->breadcrumbBar).data();
}

//  writes the data member QPointer<QQuickFolderBreadcrumbBar>
//      QQuickFolderDialogImplAttachedPrivate::breadcrumbBar
extern "C" Q_DECL_EXPORT
void ritual_set_37QQuickFolderDialogImplAttachedPrivate13breadcrumbBar(
    QQuickFolderDialogImplAttachedPrivate *self,
    QQuickFolderBreadcrumbBar *value) {
  self->breadcrumbBar = QPointer<QQuickFolderBreadcrumbBar>(value);
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  a Python function taken by a CuteQQuickFolderDialogImplAttachedPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickFolderDialogImplAttachedPrivate(
    QQuickFolderDialogImplAttachedPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickFolderDialogImplAttachedPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickFolderDialogImplAttachedPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickFolderDialogImplAttachedPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickFolderDialogImplAttachedPrivate>());
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)
