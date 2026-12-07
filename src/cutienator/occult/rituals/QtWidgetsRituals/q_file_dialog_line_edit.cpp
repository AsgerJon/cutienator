//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qfiledialog_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qfiledialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtWidgets/private/qwidgetitemdata_p.h>
#include <QtWidgets/qfiledialog.h>
#include <QtWidgets/private/qfiledialog_p.h>
#include <QtWidgets/private/qapplication_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/qfontmetrics.h>
#include <QtWidgets/qaction.h>
#include <QtWidgets/qactiongroup.h>
#include <QtWidgets/qheaderview.h>
#if QT_CONFIG(shortcut)
#  include <QtWidgets/qshortcut.h>
#endif
#include <QtWidgets/qgridlayout.h>
#if QT_CONFIG(menu)
#include <QtWidgets/qmenu.h>
#endif
#if QT_CONFIG(messagebox)
#include <QtWidgets/qmessagebox.h>
#endif
#include <stdlib.h>
#if QT_CONFIG(settings)
#include <QtCore/qsettings.h>
#endif
#include <QtCore/qdebug.h>
#if QT_CONFIG(mimetype)
#include <QtCore/qmimedatabase.h>
#endif
#if QT_CONFIG(regularexpression)
#include <QtCore/qregularexpression.h>
#endif
#include <QtWidgets/qapplication.h>
#include <QtWidgets/qstylepainter.h>
#if defined(Q_OS_UNIX)
#include <pwd.h>
#include <unistd.h> // for pathconf() on OS X
#elif defined(Q_OS_WIN)
#  include <QtCore/qt_windows.h>
#endif
#if defined(Q_OS_WASM)
#include <QtGui/private/qwasmlocalfileaccess_p.h>
#endif
#include <algorithm>
#include <QtCore/QMetaEnum>
#if QT_CONFIG(shortcut)
#  include <QtWidgets/qshortcut.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/widgets/dialogs/qfiledialog.cpp, line 4183, as _ZN19QFileDialogLineEdit13keyPressEventEP9QKeyEvent
inline void QFileDialogLineEdit::keyPressEvent(QKeyEvent *e)
{
#if QT_CONFIG(shortcut)
    int key = e->key();
#endif
    QLineEdit::keyPressEvent(e);
#if QT_CONFIG(shortcut)
    if (!e->matches(QKeySequence::Cancel) && key != Qt::Key_Back)
#endif
        e->accept();
}
//  -----------------------------------------------------------------------

//  A QFileDialogLineEdit that Python can take functions over in. Every QFileDialogLineEdit
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(filedialog)
typedef void (*CuteQFileDialogLineEditCall0)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(filedialog)
#if QT_CONFIG(lineedit)
typedef const QSize * (*CuteQFileDialogLineEditCall1)(const void *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef const QSize * (*CuteQFileDialogLineEditCall2)(const void *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall3)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall4)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall5)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall6)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall7)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall8)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall9)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall10)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall11)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall12)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall13)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall14)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall15)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall16)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall17)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall18)(const void *, QStyleOptionFrame *, int *);
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
typedef const QVariant * (*CuteQFileDialogLineEditCall19)(const void *, int, int *);
#endif  // QT_CONFIG(lineedit)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(lineedit)
typedef void (*CuteQFileDialogLineEditCall20)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(lineedit)
typedef bool (*CuteQFileDialogLineEditCall21)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQFileDialogLineEditCall22)(const void *, int *);
typedef void (*CuteQFileDialogLineEditCall23)(const void *, bool, int *);
typedef int (*CuteQFileDialogLineEditCall24)(const void *, int, int *);
typedef bool (*CuteQFileDialogLineEditCall25)(const void *, int *);
typedef void * (*CuteQFileDialogLineEditCall26)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQFileDialogLineEditCall27)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQFileDialogLineEditCall28)(const void *, QEnterEvent *, int *);
typedef void (*CuteQFileDialogLineEditCall29)(const void *, QEvent *, int *);
typedef void (*CuteQFileDialogLineEditCall30)(const void *, QMoveEvent *, int *);
typedef void (*CuteQFileDialogLineEditCall31)(const void *, QResizeEvent *, int *);
typedef void (*CuteQFileDialogLineEditCall32)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQFileDialogLineEditCall33)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQFileDialogLineEditCall34)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
typedef void (*CuteQFileDialogLineEditCall35)(const void *, QShowEvent *, int *);
typedef void (*CuteQFileDialogLineEditCall36)(const void *, QHideEvent *, int *);
typedef bool (*CuteQFileDialogLineEditCall37)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQFileDialogLineEditCall38)(const void *, int, int *);
typedef void (*CuteQFileDialogLineEditCall39)(const void *, QPainter *, int *);
typedef void * (*CuteQFileDialogLineEditCall40)(const void *, QPoint *, int *);
typedef void * (*CuteQFileDialogLineEditCall41)(const void *, int *);
typedef bool (*CuteQFileDialogLineEditCall42)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQFileDialogLineEditCall43)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogLineEditCall44)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogLineEditCall45)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogLineEditCall46)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFileDialogLineEditCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFileDialogLineEdit : public QFileDialogLineEdit {
public:
  using QFileDialogLineEdit::QFileDialogLineEdit;
  void *taken[48] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(filedialog)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(filedialog)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZNK9QLineEdit15initStyleOptionEP17QStyleOptionFrame")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(lineedit)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[26] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[32] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[42] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(filedialog)
  //  void QFileDialogLineEdit::keyPressEvent(QKeyEvent *e)
  void keyPressEvent(QKeyEvent *e) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall0 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall0>(taken[0]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QFileDialogLineEdit::keyPressEvent(e);
  }
#endif  // QT_CONFIG(filedialog)

#if QT_CONFIG(lineedit)
  //  QSize QLineEdit::sizeHint() const
  QSize sizeHint() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall1 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QLineEdit::sizeHint();
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  QSize QLineEdit::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall2 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall2>(taken[2]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QLineEdit::minimumSizeHint();
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::mousePressEvent(QMouseEvent *a0)
  void mousePressEvent(QMouseEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall3 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall3>(taken[3]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::mousePressEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::mouseMoveEvent(QMouseEvent *a0)
  void mouseMoveEvent(QMouseEvent *a0) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall4 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall4>(taken[4]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::mouseMoveEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::mouseReleaseEvent(QMouseEvent *a0)
  void mouseReleaseEvent(QMouseEvent *a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall5 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall5>(taken[5]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::mouseReleaseEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::mouseDoubleClickEvent(QMouseEvent *a0)
  void mouseDoubleClickEvent(QMouseEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall6 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall6>(taken[6]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::mouseDoubleClickEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::keyReleaseEvent(QKeyEvent *a0)
  void keyReleaseEvent(QKeyEvent *a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall7 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall7>(taken[7]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::keyReleaseEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall8 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::focusInEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall9 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall9>(taken[9]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::focusOutEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::paintEvent(QPaintEvent *a0)
  void paintEvent(QPaintEvent *a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall10 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::paintEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
  //  void QLineEdit::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall11 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall11>(taken[11]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::dragEnterEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
  //  void QLineEdit::dragMoveEvent(QDragMoveEvent *e)
  void dragMoveEvent(QDragMoveEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall12 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::dragMoveEvent(e);
  }
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
  //  void QLineEdit::dragLeaveEvent(QDragLeaveEvent *e)
  void dragLeaveEvent(QDragLeaveEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall13 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::dragLeaveEvent(e);
  }
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(lineedit)
  //  void QLineEdit::dropEvent(QDropEvent *a0)
  void dropEvent(QDropEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall14 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::dropEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall15 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::changeEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(lineedit)
  //  void QLineEdit::contextMenuEvent(QContextMenuEvent *a0)
  void contextMenuEvent(QContextMenuEvent *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall16 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::contextMenuEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall17 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall17>(taken[17]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  void QLineEdit::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall18 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall18>(taken[18]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::initStyleOption(option);
  }
#endif  // QT_CONFIG(lineedit)

#if QT_CONFIG(lineedit)
  //  QVariant QLineEdit::inputMethodQuery(Qt::InputMethodQuery a0) const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall19 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall19>(taken[19]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QLineEdit::inputMethodQuery(a0);
  }
#endif  // QT_CONFIG(lineedit)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(lineedit)
  //  void QLineEdit::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall20 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall20>(taken[20]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLineEdit::timerEvent(a0);
  }
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(lineedit)
  //  bool QLineEdit::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall21 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLineEdit::event(a0);
  }
#endif  // QT_CONFIG(lineedit)
#endif  // !defined(QT_NO_QOBJECT)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall22 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall22>(taken[22]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall23 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall23>(taken[23]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall24 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall24>(taken[24]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall25 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall26 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall26>(taken[26]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

#if QT_CONFIG(wheelevent)
  //  void QWidget::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall27 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall28 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall29 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall30 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall31 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::resizeEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall32 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall32>(taken[32]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall33 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall34 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall35 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall36 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::hideEvent(event);
  }

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall37 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall37>(taken[37]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall38 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall38>(taken[38]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall39 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall39>(taken[39]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall40 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall41 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall41>(taken[41]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall42 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall43 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall44 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall45 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall46 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall46>(taken[46]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQFileDialogLineEditCall47 cuteCall = reinterpret_cast<CuteQFileDialogLineEditCall47>(taken[47]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QFileDialogLineEdit::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QFileDialogLineEdit::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QFileDialogLineEdit::QFileDialogLineEdit(QWidget *parent)
extern "C" Q_DECL_EXPORT
QFileDialogLineEdit *ritual_ZN19QFileDialogLineEditC1EP7QWidget(
    QWidget *parent) {
  return new CuteQFileDialogLineEdit(parent);
}

//  void QFileDialogLineEdit::keyPressEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFileDialogLineEdit13keyPressEventEP9QKeyEvent(
    QFileDialogLineEdit *self,
    QKeyEvent *e) {
  self->keyPressEvent(e);
}

//  a Python function taken by a CuteQFileDialogLineEdit, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFileDialogLineEdit(
    QFileDialogLineEdit *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFileDialogLineEdit *>(self)->take(key, call);
}

//  the method list moc wrote for QFileDialogLineEdit, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFileDialogLineEdit() {
  return &QFileDialogLineEdit::staticMetaObject;
}

//  void QFileDialogLineEdit::keyPressEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QFileDialogLineEdit13keyPressEventEP9QKeyEvent(
    QFileDialogLineEdit *self,
    QKeyEvent *e) {
  self->QFileDialogLineEdit::keyPressEvent(e);
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)

//  reads the data member bool QFileDialogLineEdit::hideOnEsc
extern "C" Q_DECL_EXPORT
bool ritual_get_19QFileDialogLineEdit9hideOnEsc(QFileDialogLineEdit *self) {
  return self->hideOnEsc;
}

//  writes the data member bool QFileDialogLineEdit::hideOnEsc
extern "C" Q_DECL_EXPORT
void ritual_set_19QFileDialogLineEdit9hideOnEsc(
    QFileDialogLineEdit *self,
    bool value) {
  self->hideOnEsc = value;
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)
