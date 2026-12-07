//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsPlatform/6.12.0/QtLabsPlatform/private/qwidgetplatformdialog_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtLabsPlatform/qtlabsplatformexports.h>
#include <QtCore/private/qglobal_p.h>
#if (1) && (QT_CONFIG(colordialog) || QT_CONFIG(filedialog) || QT_CONFIG(fontdialog) || QT_CONFIG(messagebox))
#include <QtCore/private/qglobal_p.h>
#include <QtLabsPlatform/QtLabsPlatform>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsPlatform/private/qwidgetplatformdialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsPlatform/private/qwidgetplatformdialog_p.h>
#include <QtGui/qwindow.h>
#include <QtWidgets/qdialog.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/labs/platform/widgets/qwidgetplatformdialog.cpp, line 11, as _ZN21QWidgetPlatformDialog4showEP7QDialog6QFlagsIN2Qt10WindowTypeEENS3_14WindowModalityEP7QWindow
inline bool QWidgetPlatformDialog::show(QDialog *dialog, Qt::WindowFlags flags, Qt::WindowModality modality, QWindow *parent)
{
    dialog->setWindowFlags(flags);
    dialog->setWindowModality(modality);

    dialog->createWinId();
    QWindow *handle = dialog->windowHandle();
    Q_ASSERT(handle);
    handle->setTransientParent(const_cast<QWindow *>(parent));

    dialog->show();
    return true;
}
//  -----------------------------------------------------------------------

//  bool QWidgetPlatformDialog::show(QDialog *dialog, Qt::WindowFlags flags,
//      Qt::WindowModality modality, QWindow *parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QWidgetPlatformDialog4showEP7QDialog6QFlagsIN2Qt10WindowTypeEENS3_14WindowModalityEP7QWindow(
    QDialog *dialog,
    int flags,
    Qt::WindowModality modality,
    QWindow *parent) {
  return QWidgetPlatformDialog::show(
      dialog,
      QFlags<Qt::WindowType>::fromInt(flags),
      modality,
      parent);
}

//  QWidgetPlatformDialog::~QWidgetPlatformDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWidgetPlatformDialogD1Ev(QWidgetPlatformDialog *self) {
  delete self;
}

#endif  // (1) && (QT_CONFIG(colordialog) || QT_CONFIG(filedialog) || QT_CONFIG(fontdialog) || QT_CONFIG(messagebox))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (1) && (QT_CONFIG(colordialog) || QT_CONFIG(filedialog) || QT_CONFIG(fontdialog) || QT_CONFIG(messagebox))

//  QWidgetPlatformDialog::QWidgetPlatformDialog()
extern "C" Q_DECL_EXPORT
QWidgetPlatformDialog *ritual_ZN21QWidgetPlatformDialogC1Ev() {
  return new QWidgetPlatformDialog();
}

//  QWidgetPlatformDialog::QWidgetPlatformDialog(const QWidgetPlatformDialog
//      &other)
extern "C" Q_DECL_EXPORT
QWidgetPlatformDialog *ritual_ZN21QWidgetPlatformDialogC1ERKS_(
    const QWidgetPlatformDialog *other) {
  return new QWidgetPlatformDialog(*other);
}

#endif  // (1) && (QT_CONFIG(colordialog) || QT_CONFIG(filedialog) || QT_CONFIG(fontdialog) || QT_CONFIG(messagebox))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (1) && (QT_CONFIG(colordialog) || QT_CONFIG(filedialog) || QT_CONFIG(fontdialog) || QT_CONFIG(messagebox))

//  the QMetaType of QWidgetPlatformDialog, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetPlatformDialog() {
  return new QMetaType(QMetaType::fromType<QWidgetPlatformDialog>());
}

#endif  // (1) && (QT_CONFIG(colordialog) || QT_CONFIG(filedialog) || QT_CONFIG(fontdialog) || QT_CONFIG(messagebox))
