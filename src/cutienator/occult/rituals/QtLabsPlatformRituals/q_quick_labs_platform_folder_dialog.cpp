//  Written by dev_tooling.RitualGenerator from the records of QtLabsPlatform
//  /6.12.0/QtLabsPlatform/private/qquicklabsplatformfolderdialog_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLabsPlatform/qtlabsplatformexports.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_DEPRECATED_SINCE(6, 9)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtLabsPlatform/QtLabsPlatform>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformfolderdialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsPlatform/private/qquicklabsplatformdialog_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtQuick/qquickitem.h>
#include <QtQuick/qquickwindow.h>
#include <QtLabsPlatform/private/qquicklabsplatformfolderdialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformdialog.cpp, line 59, as _ZN24QQuickLabsPlatformDialogC2EN14QPlatformTheme10DialogTypeEP7QObject
inline QQuickLabsPlatformDialog::QQuickLabsPlatformDialog(QPlatformTheme::DialogType type, QObject *parent)
    : QObject(parent),
      m_visible(false),
      m_complete(false),
      m_result(0),
      m_parentWindow(nullptr),
      m_flags(Qt::Dialog),
      m_modality(Qt::WindowModal),
      m_type(type),
      m_handle(nullptr)
{
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformdialog.cpp, line 72, as _ZN24QQuickLabsPlatformDialogD2Ev
inline QQuickLabsPlatformDialog::~QQuickLabsPlatformDialog()
{
    destroy();
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformdialog.cpp, line 77, as _ZNK24QQuickLabsPlatformDialog6handleEv
inline QPlatformDialogHelper *QQuickLabsPlatformDialog::handle() const
{
    return m_handle;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 228, as _ZNK30QQuickLabsPlatformFolderDialog15useNativeDialogEv
#if QT_DEPRECATED_SINCE(6, 9)
inline bool QQuickLabsPlatformFolderDialog::useNativeDialog() const
{
    return QQuickLabsPlatformDialog::useNativeDialog()
            && !m_options->testOption(QFileDialogOptions::DontUseNativeDialog);
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 234, as _ZN30QQuickLabsPlatformFolderDialog8onCreateEP21QPlatformDialogHelper
#if QT_DEPRECATED_SINCE(6, 9)
inline void QQuickLabsPlatformFolderDialog::onCreate(QPlatformDialogHelper *dialog)
{
    if (QPlatformFileDialogHelper *fileDialog = qobject_cast<QPlatformFileDialogHelper *>(dialog)) {
        connect(fileDialog, &QPlatformFileDialogHelper::currentChanged, this, &QQuickLabsPlatformFolderDialog::currentFolderChanged);
        fileDialog->setOptions(m_options);
    }
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 242, as _ZN30QQuickLabsPlatformFolderDialog6onShowEP21QPlatformDialogHelper
#if QT_DEPRECATED_SINCE(6, 9)
inline void QQuickLabsPlatformFolderDialog::onShow(QPlatformDialogHelper *dialog)
{
    m_options->setWindowTitle(title());
    if (QPlatformFileDialogHelper *fileDialog = qobject_cast<QPlatformFileDialogHelper *>(dialog))
        fileDialog->setOptions(m_options);
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 249, as _ZN30QQuickLabsPlatformFolderDialog6acceptEv
#if QT_DEPRECATED_SINCE(6, 9)
inline void QQuickLabsPlatformFolderDialog::accept()
{
    setFolder(currentFolder());
    QQuickLabsPlatformDialog::accept();
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformdialog.cpp, line 342, as _ZNK24QQuickLabsPlatformDialog15useNativeDialogEv
inline bool QQuickLabsPlatformDialog::useNativeDialog() const
{
    return !QCoreApplication::testAttribute(Qt::AA_DontUseNativeDialogs)
            && QGuiApplicationPrivate::platformTheme()->usePlatformNativeDialog(m_type);
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformdialog.cpp, line 122, as _ZNK24QQuickLabsPlatformDialog5titleEv
inline QString QQuickLabsPlatformDialog::title() const
{
    return m_title;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformdialog.cpp, line 268, as _ZN24QQuickLabsPlatformDialog6acceptEv
inline void QQuickLabsPlatformDialog::accept()
{
    done(Accepted);
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 93, as _ZN30QQuickLabsPlatformFolderDialog9setFolderERK4QUrl
#if QT_DEPRECATED_SINCE(6, 9)
inline void QQuickLabsPlatformFolderDialog::setFolder(const QUrl &folder)
{
    if (m_folder == folder)
        return;

    m_folder = folder;
    emit folderChanged();
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 88, as _ZNK30QQuickLabsPlatformFolderDialog6folderEv
#if QT_DEPRECATED_SINCE(6, 9)
inline QUrl QQuickLabsPlatformFolderDialog::folder() const
{
    return m_folder;
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 113, as _ZNK30QQuickLabsPlatformFolderDialog13currentFolderEv
#if QT_DEPRECATED_SINCE(6, 9)
inline QUrl QQuickLabsPlatformFolderDialog::currentFolder() const
{
    if (QPlatformFileDialogHelper *fileDialog = qobject_cast<QPlatformFileDialogHelper *>(handle())) {
        const QList<QUrl> selectedFiles = fileDialog->selectedFiles();
        if (!selectedFiles.isEmpty())
            return selectedFiles.first();
        return fileDialog->directory();
    }
    return m_options->initialDirectory();
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 124, as _ZN30QQuickLabsPlatformFolderDialog16setCurrentFolderERK4QUrl
#if QT_DEPRECATED_SINCE(6, 9)
inline void QQuickLabsPlatformFolderDialog::setCurrentFolder(const QUrl &folder)
{
    if (QPlatformFileDialogHelper *fileDialog = qobject_cast<QPlatformFileDialogHelper *>(handle()))
        fileDialog->setDirectory(folder);
    m_options->setInitialDirectory(folder);
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 147, as _ZNK30QQuickLabsPlatformFolderDialog7optionsEv
#if QT_DEPRECATED_SINCE(6, 9)
inline QFileDialogOptions::FileDialogOptions QQuickLabsPlatformFolderDialog::options() const
{
    return m_options->options();
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 178, as _ZNK30QQuickLabsPlatformFolderDialog11acceptLabelEv
#if QT_DEPRECATED_SINCE(6, 9)
inline QString QQuickLabsPlatformFolderDialog::acceptLabel() const
{
    return m_options->labelText(QFileDialogOptions::Accept);
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformfolderdialog.cpp, line 209, as _ZNK30QQuickLabsPlatformFolderDialog11rejectLabelEv
#if QT_DEPRECATED_SINCE(6, 9)
inline QString QQuickLabsPlatformFolderDialog::rejectLabel() const
{
    return m_options->labelText(QFileDialogOptions::Reject);
}
#endif  // QT_DEPRECATED_SINCE(6, 9)
//  -----------------------------------------------------------------------

//  Only a class built on QQuickLabsPlatformFolderDialog may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickLabsPlatformFolderDialog : QQuickLabsPlatformFolderDialog {
  using QQuickLabsPlatformFolderDialog::useNativeDialog;
  using QQuickLabsPlatformFolderDialog::onShow;
};

//  const QMetaObject *QQuickLabsPlatformFolderDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK30QQuickLabsPlatformFolderDialog10metaObjectEv(
    const QQuickLabsPlatformFolderDialog *self) {
  return self->metaObject();
}

//  void *QQuickLabsPlatformFolderDialog::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN30QQuickLabsPlatformFolderDialog11qt_metacastEPKc(
    QQuickLabsPlatformFolderDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickLabsPlatformFolderDialog::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN30QQuickLabsPlatformFolderDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickLabsPlatformFolderDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  const QMetaObject *QQuickLabsPlatformFolderDialog::qmlExtendedNamespace()
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZN30QQuickLabsPlatformFolderDialog20qmlExtendedNamespaceEv() {
  return QQuickLabsPlatformFolderDialog::qmlExtendedNamespace();
}

//  void QQuickLabsPlatformFolderDialog::qt_qmlMarker_extendedNamespace()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog30qt_qmlMarker_extendedNamespaceEv(
    QQuickLabsPlatformFolderDialog *self) {
  self->qt_qmlMarker_extendedNamespace();
}

#if QT_DEPRECATED_SINCE(6, 9)
//  QUrl QQuickLabsPlatformFolderDialog::folder() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK30QQuickLabsPlatformFolderDialog6folderEv(
    const QQuickLabsPlatformFolderDialog *self) {
  return new QUrl(self->folder());
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

#if QT_DEPRECATED_SINCE(6, 9)
//  QUrl QQuickLabsPlatformFolderDialog::currentFolder() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK30QQuickLabsPlatformFolderDialog13currentFolderEv(
    const QQuickLabsPlatformFolderDialog *self) {
  return new QUrl(self->currentFolder());
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

#if QT_DEPRECATED_SINCE(6, 9)
//  void QQuickLabsPlatformFolderDialog::setCurrentFolder(const QUrl &folder)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog16setCurrentFolderERK4QUrl(
    QQuickLabsPlatformFolderDialog *self,
    const QUrl *folder) {
  self->setCurrentFolder(*folder);
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

#if QT_DEPRECATED_SINCE(6, 9)
//  QFileDialogOptions::FileDialogOptions
//      QQuickLabsPlatformFolderDialog::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK30QQuickLabsPlatformFolderDialog7optionsEv(
    const QQuickLabsPlatformFolderDialog *self) {
  return static_cast<int>(self->options().toInt());
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

#if QT_DEPRECATED_SINCE(6, 9)
//  QString QQuickLabsPlatformFolderDialog::acceptLabel() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QQuickLabsPlatformFolderDialog11acceptLabelEv(
    const QQuickLabsPlatformFolderDialog *self) {
  return new QString(self->acceptLabel());
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

#if QT_DEPRECATED_SINCE(6, 9)
//  QString QQuickLabsPlatformFolderDialog::rejectLabel() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QQuickLabsPlatformFolderDialog11rejectLabelEv(
    const QQuickLabsPlatformFolderDialog *self) {
  return new QString(self->rejectLabel());
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  void QQuickLabsPlatformFolderDialog::folderChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog13folderChangedEv(
    QQuickLabsPlatformFolderDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformFolderDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "folderChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "folderChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformFolderDialog::currentFolderChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog20currentFolderChangedEv(
    QQuickLabsPlatformFolderDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformFolderDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "currentFolderChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "currentFolderChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformFolderDialog::optionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog14optionsChangedEv(
    QQuickLabsPlatformFolderDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformFolderDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "optionsChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "optionsChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformFolderDialog::acceptLabelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog18acceptLabelChangedEv(
    QQuickLabsPlatformFolderDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformFolderDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "acceptLabelChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "acceptLabelChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformFolderDialog::rejectLabelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog18rejectLabelChangedEv(
    QQuickLabsPlatformFolderDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformFolderDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "rejectLabelChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "rejectLabelChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  bool QQuickLabsPlatformFolderDialog::useNativeDialog() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QQuickLabsPlatformFolderDialog15useNativeDialogEv(
    const QQuickLabsPlatformFolderDialog *self) {
  return self->useNativeDialog();
}

//  void QQuickLabsPlatformFolderDialog::onCreate(QPlatformDialogHelper
//      *dialog)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog8onCreateEP21QPlatformDialogHelper(
    QQuickLabsPlatformFolderDialog *self,
    QPlatformDialogHelper *dialog) {
  self->onCreate(dialog);
}

//  void QQuickLabsPlatformFolderDialog::onShow(QPlatformDialogHelper
//      *dialog)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog6onShowEP21QPlatformDialogHelper(
    QQuickLabsPlatformFolderDialog *self,
    QPlatformDialogHelper *dialog) {
  self->onShow(dialog);
}

//  void QQuickLabsPlatformFolderDialog::accept()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickLabsPlatformFolderDialog6acceptEv(
    QQuickLabsPlatformFolderDialog *self) {
  self->accept();
}

#if QT_DEPRECATED_SINCE(6, 9)
//  bool QQuickLabsPlatformFolderDialog::useNativeDialog() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK30QQuickLabsPlatformFolderDialog15useNativeDialogEv(
    const QQuickLabsPlatformFolderDialog *self) {
  return static_cast<const OwnQQuickLabsPlatformFolderDialog *>(self)->OwnQQuickLabsPlatformFolderDialog::useNativeDialog();
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

#if QT_DEPRECATED_SINCE(6, 9)
//  void QQuickLabsPlatformFolderDialog::onShow(QPlatformDialogHelper
//      *dialog)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN30QQuickLabsPlatformFolderDialog6onShowEP21QPlatformDialogHelper(
    QQuickLabsPlatformFolderDialog *self,
    QPlatformDialogHelper *dialog) {
  static_cast<OwnQQuickLabsPlatformFolderDialog *>(self)->OwnQQuickLabsPlatformFolderDialog::onShow(
      dialog);
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

#endif  // QT_DEPRECATED_SINCE(6, 9)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_DEPRECATED_SINCE(6, 9)

//  reads the data member QUrl QQuickLabsPlatformFolderDialog::m_folder
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_30QQuickLabsPlatformFolderDialog8m_folder(
    QQuickLabsPlatformFolderDialog *self) {
  return &self->m_folder;
}

//  writes the data member QUrl QQuickLabsPlatformFolderDialog::m_folder
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickLabsPlatformFolderDialog8m_folder(
    QQuickLabsPlatformFolderDialog *self,
    const QUrl *value) {
  self->m_folder = *value;
}

#endif  // QT_DEPRECATED_SINCE(6, 9)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/QtGui>
#include <QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h>

#if QT_DEPRECATED_SINCE(6, 9)

//  reads the data member QSharedPointer<QFileDialogOptions>
//      QQuickLabsPlatformFolderDialog::m_options
extern "C" Q_DECL_EXPORT
QSharedPointer<QFileDialogOptions> *ritual_get_30QQuickLabsPlatformFolderDialog9m_options(
    QQuickLabsPlatformFolderDialog *self) {
  return new QSharedPointer<QFileDialogOptions>(self->m_options);
}

//  writes the data member QSharedPointer<QFileDialogOptions>
//      QQuickLabsPlatformFolderDialog::m_options
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickLabsPlatformFolderDialog9m_options(
    QQuickLabsPlatformFolderDialog *self,
    const QSharedPointer<QFileDialogOptions> *value) {
  self->m_options = value ? *value : QSharedPointer<QFileDialogOptions>();
}

//  a QSharedPointer<QFileDialogOptions> Python holds (get)
extern "C" Q_DECL_EXPORT
QFileDialogOptions *ritual_get_QQuickLabsPlatformFolderDialog__qsp_QFileDialogOptions(
    QSharedPointer<QFileDialogOptions> *self) {
  return self->get();
}

//  a QSharedPointer<QFileDialogOptions> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QFileDialogOptions> *ritual_share_QQuickLabsPlatformFolderDialog__qsp_QFileDialogOptions(
    QFileDialogOptions *self) {
  return new QSharedPointer<QFileDialogOptions>(self);
}

//  a QSharedPointer<QFileDialogOptions> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickLabsPlatformFolderDialog__qsp_QFileDialogOptions(
    QSharedPointer<QFileDialogOptions> *self) {
  delete self;
}

#endif  // QT_DEPRECATED_SINCE(6, 9)
