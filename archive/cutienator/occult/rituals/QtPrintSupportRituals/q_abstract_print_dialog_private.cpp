//  Written by dev_tooling.RitualGenerator from the records of
//  QtPrintSupport/6.12.0/QtPrintSupport/private/qabstractprintdialog_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtPrintSupport/qtprintsupportglobal.h>
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#if QT_CONFIG(printdialog)
#if QT_CONFIG(printdialog)
#include <QtPrintSupport/private/qtprintsupportglobal_p.h>
#if QT_CONFIG(printdialog)
#include <QtPrintSupport/qabstractprintdialog.h>
#endif
#include <QtPrintSupport/QtPrintSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/private/qabstractprintdialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qwidget.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformbackingstore.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPrintSupport/private/qabstractprintdialog_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtPrintSupport/qprintdialog.h>
#include <QtPrintSupport/qprinter.h>
#include <QtPrintSupport/private/qprinter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/printsupport/dialogs/qabstractprintdialog.cpp, line 245, as _ZN27QAbstractPrintDialogPrivate10setPrinterEP8QPrinter
inline void QAbstractPrintDialogPrivate::setPrinter(QPrinter *newPrinter)
{
    if (newPrinter) {
        printer = newPrinter;
        ownsPrinter = false;
        if (printer->fromPage() || printer->toPage())
            options |= QAbstractPrintDialog::PrintPageRange;
    } else {
        printer = new QPrinter;
        ownsPrinter = true;
    }
    pd = printer->d_func();
}
//  -----------------------------------------------------------------------

//  A QAbstractPrintDialogPrivate that Python can take functions over in. Every QAbstractPrintDialogPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(printdialog)
typedef void (*CuteQAbstractPrintDialogPrivateCall0)(const void *, const QList<QWidget *> *, int *);
#endif  // QT_CONFIG(printdialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQAbstractPrintDialogPrivateCall1)(const void *, bool, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef bool (*CuteQAbstractPrintDialogPrivateCall2)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQAbstractPrintDialogPrivateCall3)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef int (*CuteQAbstractPrintDialogPrivateCall4)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQAbstractPrintDialogPrivateCall5)(const void *, QPlatformDialogHelper *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQAbstractPrintDialogPrivateCall6)(const void *, QPlatformDialogHelper *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQAbstractPrintDialogPrivateCall7)(const void *, int, QPlatformDialogHelper *, int *);
#endif  // QT_CONFIG(dialog)
typedef void (*CuteQAbstractPrintDialogPrivateCall8)(const void *, int, int *);
typedef void (*CuteQAbstractPrintDialogPrivateCall9)(const void *, int *);
typedef void * (*CuteQAbstractPrintDialogPrivateCall10)(const void *, int *);
typedef const QPlatformBackingStoreRhiConfig * (*CuteQAbstractPrintDialogPrivateCall11)(const void *, int *);
typedef const QWidgetPrivate::TextureData * (*CuteQAbstractPrintDialogPrivateCall12)(const void *, int *);
typedef int (*CuteQAbstractPrintDialogPrivateCall13)(const void *, int *);
typedef const QImage * (*CuteQAbstractPrintDialogPrivateCall14)(const void *, int *);
typedef void (*CuteQAbstractPrintDialogPrivateCall15)(const void *, int *);
typedef void (*CuteQAbstractPrintDialogPrivateCall16)(const void *, int *);
typedef void (*CuteQAbstractPrintDialogPrivateCall17)(const void *, int *);
typedef void (*CuteQAbstractPrintDialogPrivateCall18)(const void *, int *);
typedef void (*CuteQAbstractPrintDialogPrivateCall19)(const void *, int *);
typedef void (*CuteQAbstractPrintDialogPrivateCall20)(const void *, int *);
typedef void (*CuteQAbstractPrintDialogPrivateCall21)(const void *, int *);
typedef bool (*CuteQAbstractPrintDialogPrivateCall22)(const void *, int *);
typedef bool (*CuteQAbstractPrintDialogPrivateCall23)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAbstractPrintDialogPrivateCall24)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAbstractPrintDialogPrivate : public QAbstractPrintDialogPrivate {
public:
  using QAbstractPrintDialogPrivate::QAbstractPrintDialogPrivate;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(printdialog)
    if (!std::strcmp(key, "_ZN27QAbstractPrintDialogPrivate7setTabsERK5QListIP7QWidgetE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(printdialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QWidgetPrivate10setVisibleEb")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK14QDialogPrivate17canBeNativeDialogEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QWidgetPrivate8recreateEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK14QDialogPrivate10dialogCodeEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QDialogPrivate10initHelperEP21QPlatformDialogHelper")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QDialogPrivate17helperPrepareShowEP21QPlatformDialogHelper")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QDialogPrivate10helperDoneEN7QDialog10DialogCodeEP21QPlatformDialogHelper")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14setWindowFlagsE6QFlagsIN2Qt10WindowTypeEE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14aboutToDestroyEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate11focusObjectEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWidgetPrivate9rhiConfigEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWidgetPrivate7textureEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate16textureListFlagsEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate15grabFramebufferEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate25beginBackingStorePaintingEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate23endBackingStorePaintingEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate12beginComposeEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate10endComposeEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate29initializeViewportFramebufferEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate25resizeViewportFramebufferEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14resolveSamplesEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate15isStereoEnabledEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate24toggleStereoTargetBufferEv")) {
      taken[23] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(printdialog)
  //  void QAbstractPrintDialogPrivate::setTabs(const QList<QWidget *> &a0)
  void setTabs(const QList<QWidget *> &a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall0 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractPrintDialogPrivate::setTabs(a0);
  }
#endif  // QT_CONFIG(printdialog)

#if QT_CONFIG(dialog)
  //  void QDialogPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall1 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall1>(taken[1]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialogPrivate::setVisible(visible);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  bool QDialogPrivate::canBeNativeDialog() const
  bool canBeNativeDialog() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall2 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialogPrivate::canBeNativeDialog();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialogPrivate::recreate()
  void recreate() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall3 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialogPrivate::recreate();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  int QDialogPrivate::dialogCode() const
  int dialogCode() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall4 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDialogPrivate::dialogCode();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialogPrivate::initHelper(QPlatformDialogHelper *a0)
  void initHelper(QPlatformDialogHelper *a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall5 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialogPrivate::initHelper(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)
  void helperPrepareShow(QPlatformDialogHelper *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall6 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialogPrivate::helperPrepareShow(a0);
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialogPrivate::helperDone(QDialog::DialogCode a0,
  //      QPlatformDialogHelper *a1)
  void helperDone(
      QDialog::DialogCode a0,
      QPlatformDialogHelper *a1) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall7 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall7>(taken[7]);
      cuteCall(this, static_cast<int>(a0), a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QDialogPrivate::helperDone(a0, a1);
  }
#endif  // QT_CONFIG(dialog)

  //  void QWidgetPrivate::setWindowFlags(Qt::WindowFlags windowFlags)
  void setWindowFlags(Qt::WindowFlags windowFlags) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall8 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall8>(taken[8]);
      cuteCall(this, static_cast<int>(windowFlags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::setWindowFlags(windowFlags);
  }

  //  void QWidgetPrivate::aboutToDestroy()
  void aboutToDestroy() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall9 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::aboutToDestroy();
  }

  //  QObject *QWidgetPrivate::focusObject()
  QObject *focusObject() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall10 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QWidgetPrivate::focusObject();
  }

  //  QPlatformBackingStoreRhiConfig QWidgetPrivate::rhiConfig() const
  QPlatformBackingStoreRhiConfig rhiConfig() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall11 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall11>(taken[11]);
      const QPlatformBackingStoreRhiConfig * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidgetPrivate::rhiConfig();
  }

  //  TextureData QWidgetPrivate::texture() const
  QWidgetPrivate::TextureData texture() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall12 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall12>(taken[12]);
      const QWidgetPrivate::TextureData * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidgetPrivate::texture();
  }

  //  QPlatformTextureList::Flags QWidgetPrivate::textureListFlags()
  QPlatformTextureList::Flags textureListFlags() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall13 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall13>(taken[13]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QPlatformTextureList::Flag>::fromInt(cuteGiven);
    }
    return QWidgetPrivate::textureListFlags();
  }

  //  QImage QWidgetPrivate::grabFramebuffer()
  QImage grabFramebuffer() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall14 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall14>(taken[14]);
      const QImage * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidgetPrivate::grabFramebuffer();
  }

  //  void QWidgetPrivate::beginBackingStorePainting()
  void beginBackingStorePainting() override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall15 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall15>(taken[15]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::beginBackingStorePainting();
  }

  //  void QWidgetPrivate::endBackingStorePainting()
  void endBackingStorePainting() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall16 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall16>(taken[16]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::endBackingStorePainting();
  }

  //  void QWidgetPrivate::beginCompose()
  void beginCompose() override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall17 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall17>(taken[17]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::beginCompose();
  }

  //  void QWidgetPrivate::endCompose()
  void endCompose() override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall18 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall18>(taken[18]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::endCompose();
  }

  //  void QWidgetPrivate::initializeViewportFramebuffer()
  void initializeViewportFramebuffer() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall19 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::initializeViewportFramebuffer();
  }

  //  void QWidgetPrivate::resizeViewportFramebuffer()
  void resizeViewportFramebuffer() override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall20 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall20>(taken[20]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::resizeViewportFramebuffer();
  }

  //  void QWidgetPrivate::resolveSamples()
  void resolveSamples() override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall21 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall21>(taken[21]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetPrivate::resolveSamples();
  }

  //  bool QWidgetPrivate::isStereoEnabled()
  bool isStereoEnabled() override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall22 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidgetPrivate::isStereoEnabled();
  }

  //  bool QWidgetPrivate::toggleStereoTargetBuffer()
  bool toggleStereoTargetBuffer() override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall23 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidgetPrivate::toggleStereoTargetBuffer();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAbstractPrintDialogPrivateCall24 cuteCall = reinterpret_cast<CuteQAbstractPrintDialogPrivateCall24>(taken[24]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAbstractPrintDialog *QAbstractPrintDialogPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractPrintDialog *ritual_ZN27QAbstractPrintDialogPrivate6q_funcEv(
    QAbstractPrintDialogPrivate *self) {
  return self->q_func();
}

//  const QAbstractPrintDialog *QAbstractPrintDialogPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractPrintDialog *ritual_ZNK27QAbstractPrintDialogPrivate6q_funcEv(
    const QAbstractPrintDialogPrivate *self) {
  return self->q_func();
}

//  QAbstractPrintDialogPrivate::QAbstractPrintDialogPrivate()
extern "C" Q_DECL_EXPORT
QAbstractPrintDialogPrivate *ritual_ZN27QAbstractPrintDialogPrivateC1Ev() {
  return new CuteQAbstractPrintDialogPrivate();
}

//  void QAbstractPrintDialogPrivate::setTabs(const QList<QWidget *> &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAbstractPrintDialogPrivate7setTabsERK5QListIP7QWidgetE(
    QAbstractPrintDialogPrivate *self,
    const QList<QWidget *> *a0) {
  self->setTabs(*a0);
}

//  void QAbstractPrintDialogPrivate::setPrinter(QPrinter *newPrinter)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAbstractPrintDialogPrivate10setPrinterEP8QPrinter(
    QAbstractPrintDialogPrivate *self,
    QPrinter *newPrinter) {
  self->setPrinter(newPrinter);
}

//  a Python function taken by a CuteQAbstractPrintDialogPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractPrintDialogPrivate(
    QAbstractPrintDialogPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractPrintDialogPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(printdialog)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(printdialog)
#if QT_CONFIG(printdialog)
#include <QtCore/qbytearray.h>

//  reads the data member QPrinter * QAbstractPrintDialogPrivate::printer
extern "C" Q_DECL_EXPORT
QPrinter *ritual_get_27QAbstractPrintDialogPrivate7printer(
    QAbstractPrintDialogPrivate *self) {
  return self->printer;
}

//  writes the data member QPrinter * QAbstractPrintDialogPrivate::printer
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractPrintDialogPrivate7printer(
    QAbstractPrintDialogPrivate *self,
    QPrinter *value) {
  self->printer = value;
}

//  reads the data member QPrinterPrivate * QAbstractPrintDialogPrivate::pd
extern "C" Q_DECL_EXPORT
QPrinterPrivate *ritual_get_27QAbstractPrintDialogPrivate2pd(
    QAbstractPrintDialogPrivate *self) {
  return self->pd;
}

//  writes the data member QPrinterPrivate * QAbstractPrintDialogPrivate::pd
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractPrintDialogPrivate2pd(
    QAbstractPrintDialogPrivate *self,
    QPrinterPrivate *value) {
  self->pd = value;
}

//  reads the data member QByteArray
//      QAbstractPrintDialogPrivate::memberToDisconnectOnClose
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_27QAbstractPrintDialogPrivate25memberToDisconnectOnClose(
    QAbstractPrintDialogPrivate *self) {
  return &self->memberToDisconnectOnClose;
}

//  writes the data member QByteArray
//      QAbstractPrintDialogPrivate::memberToDisconnectOnClose
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractPrintDialogPrivate25memberToDisconnectOnClose(
    QAbstractPrintDialogPrivate *self,
    const QByteArray *value) {
  self->memberToDisconnectOnClose = *value;
}

//  reads the data member QAbstractPrintDialog::PrintDialogOptions
//      QAbstractPrintDialogPrivate::options
extern "C" Q_DECL_EXPORT
int ritual_get_27QAbstractPrintDialogPrivate7options(
    QAbstractPrintDialogPrivate *self) {
  return static_cast<int>(self->options.toInt());
}

//  writes the data member QAbstractPrintDialog::PrintDialogOptions
//      QAbstractPrintDialogPrivate::options
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractPrintDialogPrivate7options(
    QAbstractPrintDialogPrivate *self,
    int value) {
  self->options = QFlags<QAbstractPrintDialog::PrintDialogOption>::fromInt(value);
}

//  reads the data member int QAbstractPrintDialogPrivate::minPage
extern "C" Q_DECL_EXPORT
int ritual_get_27QAbstractPrintDialogPrivate7minPage(
    QAbstractPrintDialogPrivate *self) {
  return self->minPage;
}

//  writes the data member int QAbstractPrintDialogPrivate::minPage
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractPrintDialogPrivate7minPage(
    QAbstractPrintDialogPrivate *self,
    int value) {
  self->minPage = value;
}

//  reads the data member int QAbstractPrintDialogPrivate::maxPage
extern "C" Q_DECL_EXPORT
int ritual_get_27QAbstractPrintDialogPrivate7maxPage(
    QAbstractPrintDialogPrivate *self) {
  return self->maxPage;
}

//  writes the data member int QAbstractPrintDialogPrivate::maxPage
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractPrintDialogPrivate7maxPage(
    QAbstractPrintDialogPrivate *self,
    int value) {
  self->maxPage = value;
}

//  reads the data member bool QAbstractPrintDialogPrivate::ownsPrinter
extern "C" Q_DECL_EXPORT
bool ritual_get_27QAbstractPrintDialogPrivate11ownsPrinter(
    QAbstractPrintDialogPrivate *self) {
  return self->ownsPrinter;
}

//  writes the data member bool QAbstractPrintDialogPrivate::ownsPrinter
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractPrintDialogPrivate11ownsPrinter(
    QAbstractPrintDialogPrivate *self,
    bool value) {
  self->ownsPrinter = value;
}

#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(printdialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(printdialog)
#if QT_CONFIG(printdialog)

//  void QAbstractPrintDialogPrivate::setTabs(const QList<QWidget *> &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QAbstractPrintDialogPrivate7setTabsERK5QListIP7QWidgetE(
    QAbstractPrintDialogPrivate *self,
    const QList<QWidget *> *a0) {
  self->QAbstractPrintDialogPrivate::setTabs(*a0);
}

#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(printdialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

#if QT_CONFIG(printdialog)
#if QT_CONFIG(printdialog)

//  reads the data member QPointer<QObject>
//      QAbstractPrintDialogPrivate::receiverToDisconnectOnClose
extern "C" Q_DECL_EXPORT
QObject *ritual_get_27QAbstractPrintDialogPrivate27receiverToDisconnectOnClose(
    QAbstractPrintDialogPrivate *self) {
  return (self->receiverToDisconnectOnClose).data();
}

//  writes the data member QPointer<QObject>
//      QAbstractPrintDialogPrivate::receiverToDisconnectOnClose
extern "C" Q_DECL_EXPORT
void ritual_set_27QAbstractPrintDialogPrivate27receiverToDisconnectOnClose(
    QAbstractPrintDialogPrivate *self,
    QObject *value) {
  self->receiverToDisconnectOnClose = QPointer<QObject>(value);
}

#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(printdialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(printdialog)
#if QT_CONFIG(printdialog)

//  the QMetaType of QAbstractPrintDialogPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractPrintDialogPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractPrintDialogPrivate>());
}

#endif  // QT_CONFIG(printdialog)
#endif  // QT_CONFIG(printdialog)
