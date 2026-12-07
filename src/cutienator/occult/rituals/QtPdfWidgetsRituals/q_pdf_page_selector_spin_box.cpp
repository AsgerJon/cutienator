//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdfWidgets/6.12.0/QtPdfWidgets/private/qpdfpageselector_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtCore/private/qglobal_p.h>
#include <QtPdfWidgets/QtPdfWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdfWidgets/private/qpdfpageselector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPdfWidgets/qpdfpageselector.h>
#include <QtPdfWidgets/private/qpdfpageselector_p.h>
#include <QtPdf/QPdfDocument>
#include <QtWidgets/qboxlayout.h>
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

//  from ../qtwebengine/src/pdfwidgets/qpdfpageselector.cpp, line 146, as _ZNK23QPdfPageSelectorSpinBox13valueFromTextERK7QString
inline int QPdfPageSelectorSpinBox::valueFromText(const QString &text) const
{
    if (!m_document)
        return 0;

    return m_document->pageIndexForLabel(text.trimmed());
}

//  from ../qtwebengine/src/pdfwidgets/qpdfpageselector.cpp, line 154, as _ZNK23QPdfPageSelectorSpinBox13textFromValueEi
inline QString QPdfPageSelectorSpinBox::textFromValue(int value) const
{
    if (!m_document)
        return {};

    return m_document->pageLabel(value);
}

//  from ../qtwebengine/src/pdfwidgets/qpdfpageselector.cpp, line 143, as _ZN23QPdfPageSelectorSpinBoxD1Ev
inline QPdfPageSelectorSpinBox::~QPdfPageSelectorSpinBox()
    = default;

//  from ../qtwebengine/src/pdfwidgets/qpdfpageselector.cpp, line 110, as _ZN23QPdfPageSelectorSpinBox21documentStatusChangedEv
inline void QPdfPageSelectorSpinBox::documentStatusChanged()
{
    if (m_document && m_document->status() == QPdfDocument::Status::Ready) {
        setMaximum(m_document->pageCount() - 1);
        setValue(0);
    }
}

//  from ../qtwebengine/src/pdfwidgets/qpdfpageselector.cpp, line 162, as _ZNK23QPdfPageSelectorSpinBox8validateER7QStringRi
inline QValidator::State QPdfPageSelectorSpinBox::validate(QString &text, int &pos) const
{
    Q_UNUSED(pos);
    return valueFromText(text) >= 0 ? QValidator::Acceptable : QValidator::Intermediate;
}
//  -----------------------------------------------------------------------

//  Only a class built on QPdfPageSelectorSpinBox may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQPdfPageSelectorSpinBox : QPdfPageSelectorSpinBox {
  using QPdfPageSelectorSpinBox::valueFromText;
  using QPdfPageSelectorSpinBox::textFromValue;
  using QPdfPageSelectorSpinBox::validate;
};

//  A QPdfPageSelectorSpinBox that Python can take functions over in. Every QPdfPageSelectorSpinBox
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(spinbox)
typedef int (*CuteQPdfPageSelectorSpinBoxCall0)(const void *, const QString *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef QString * (*CuteQPdfPageSelectorSpinBoxCall1)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef int (*CuteQPdfPageSelectorSpinBoxCall2)(const void *, QString *, int *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef bool (*CuteQPdfPageSelectorSpinBoxCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall4)(const void *, QString *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QSize * (*CuteQPdfPageSelectorSpinBoxCall5)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QSize * (*CuteQPdfPageSelectorSpinBoxCall6)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef const QVariant * (*CuteQPdfPageSelectorSpinBoxCall7)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall8)(const void *, int, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall9)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall10)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall11)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall12)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall13)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall14)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall15)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
typedef void (*CuteQPdfPageSelectorSpinBoxCall16)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall17)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall18)(const void *, QCloseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall19)(const void *, QHideEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall20)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall21)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall22)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall23)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall24)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall25)(const void *, QShowEvent *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef void (*CuteQPdfPageSelectorSpinBoxCall26)(const void *, QStyleOptionSpinBox *, int *);
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
typedef int (*CuteQPdfPageSelectorSpinBoxCall27)(const void *, int *);
#endif  // QT_CONFIG(spinbox)
typedef int (*CuteQPdfPageSelectorSpinBoxCall28)(const void *, int *);
typedef void (*CuteQPdfPageSelectorSpinBoxCall29)(const void *, bool, int *);
typedef int (*CuteQPdfPageSelectorSpinBoxCall30)(const void *, int, int *);
typedef bool (*CuteQPdfPageSelectorSpinBoxCall31)(const void *, int *);
typedef void * (*CuteQPdfPageSelectorSpinBoxCall32)(const void *, int *);
typedef void (*CuteQPdfPageSelectorSpinBoxCall33)(const void *, QMouseEvent *, int *);
typedef void (*CuteQPdfPageSelectorSpinBoxCall34)(const void *, QEnterEvent *, int *);
typedef void (*CuteQPdfPageSelectorSpinBoxCall35)(const void *, QEvent *, int *);
typedef void (*CuteQPdfPageSelectorSpinBoxCall36)(const void *, QMoveEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQPdfPageSelectorSpinBoxCall37)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQPdfPageSelectorSpinBoxCall38)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPdfPageSelectorSpinBoxCall39)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPdfPageSelectorSpinBoxCall40)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPdfPageSelectorSpinBoxCall41)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQPdfPageSelectorSpinBoxCall42)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef bool (*CuteQPdfPageSelectorSpinBoxCall43)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQPdfPageSelectorSpinBoxCall44)(const void *, int, int *);
typedef void (*CuteQPdfPageSelectorSpinBoxCall45)(const void *, QPainter *, int *);
typedef void * (*CuteQPdfPageSelectorSpinBoxCall46)(const void *, QPoint *, int *);
typedef void * (*CuteQPdfPageSelectorSpinBoxCall47)(const void *, int *);
typedef void (*CuteQPdfPageSelectorSpinBoxCall48)(const void *, QInputMethodEvent *, int *);
typedef bool (*CuteQPdfPageSelectorSpinBoxCall49)(const void *, bool, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPdfPageSelectorSpinBoxCall50)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfPageSelectorSpinBoxCall51)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfPageSelectorSpinBoxCall52)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfPageSelectorSpinBoxCall53)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPdfPageSelectorSpinBoxCall54)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPdfPageSelectorSpinBox : public QPdfPageSelectorSpinBox {
public:
  using QPdfPageSelectorSpinBox::QPdfPageSelectorSpinBox;
  void *taken[55] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK8QSpinBox13valueFromTextERK7QString")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK8QSpinBox13textFromValueEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox8validateER7QStringRi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox5fixupER7QString")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN16QAbstractSpinBox6stepByEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN16QAbstractSpinBox5clearEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#endif  // QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox15initStyleOptionEP19QStyleOptionSpinBox")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
#if QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK16QAbstractSpinBox11stepEnabledEv")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(spinbox)
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[36] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[49] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[52] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[53] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[54] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(spinbox)
  //  int QPdfPageSelectorSpinBox::valueFromText(const QString &text) const
  int valueFromText(const QString &text) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall0 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &text, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPdfPageSelectorSpinBox::valueFromText(text);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QString QPdfPageSelectorSpinBox::textFromValue(int value) const
  QString textFromValue(int value) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall1 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall1>(taken[1]);
      QString * cuteGiven = cuteCall(this, value, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QPdfPageSelectorSpinBox::textFromValue(value);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QValidator::State QPdfPageSelectorSpinBox::validate(QString &text,
  //      int &pos) const
  QValidator::State validate(QString &text, int &pos) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall2 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &text, &pos, &cuteHandled);
      if (cuteHandled) return static_cast<QValidator::State>(cuteGiven);
    }
    return QPdfPageSelectorSpinBox::validate(text, pos);
  }
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
  //  bool QSpinBox::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall3 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSpinBox::event(event);
  }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(spinbox)
  //  void QSpinBox::fixup(QString &str) const
  void fixup(QString &str) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall4 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall4>(taken[4]);
      cuteCall(this, &str, &cuteHandled);
      if (cuteHandled) return;
    }
    QSpinBox::fixup(str);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QSize QAbstractSpinBox::sizeHint() const
  QSize sizeHint() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall5 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall5>(taken[5]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSpinBox::sizeHint();
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QSize QAbstractSpinBox::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall6 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall6>(taken[6]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSpinBox::minimumSizeHint();
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  QVariant QAbstractSpinBox::inputMethodQuery(Qt::InputMethodQuery a0)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery a0) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall7 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall7>(taken[7]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractSpinBox::inputMethodQuery(a0);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::stepBy(int steps)
  void stepBy(int steps) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall8 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall8>(taken[8]);
      cuteCall(this, steps, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::stepBy(steps);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::clear()
  void clear() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall9 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::clear();
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall10 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::resizeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall11 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::keyPressEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall12 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::keyReleaseEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall13 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::wheelEvent(event);
  }
#endif  // QT_CONFIG(spinbox)
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall14 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::focusInEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall15 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::focusOutEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(spinbox)
#if QT_CONFIG(contextmenu)
  //  void QAbstractSpinBox::contextMenuEvent(QContextMenuEvent *event)
  void contextMenuEvent(QContextMenuEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall16 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::contextMenuEvent(event);
  }
#endif  // QT_CONFIG(contextmenu)
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_CONTEXTMENU)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall17 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::changeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall18 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::closeEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall19 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::hideEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall20 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::mousePressEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall21 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall22 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall23 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::timerEvent(event);
  }
#endif  // QT_CONFIG(spinbox)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall24 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::paintEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall25 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::showEvent(event);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  void QAbstractSpinBox::initStyleOption(QStyleOptionSpinBox *option)
  //      const
  void initStyleOption(QStyleOptionSpinBox *option) const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall26 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall26>(taken[26]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSpinBox::initStyleOption(option);
  }
#endif  // QT_CONFIG(spinbox)

#if QT_CONFIG(spinbox)
  //  StepEnabled QAbstractSpinBox::stepEnabled() const
  QAbstractSpinBox::StepEnabled stepEnabled() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall27 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall27>(taken[27]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QAbstractSpinBox::StepEnabledFlag>::fromInt(cuteGiven);
    }
    return QAbstractSpinBox::stepEnabled();
  }
#endif  // QT_CONFIG(spinbox)

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall28 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall28>(taken[28]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall29 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall29>(taken[29]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall30 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall30>(taken[30]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall31 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall31>(taken[31]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall32 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall32>(taken[32]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall33 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::mouseDoubleClickEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall34 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall35 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall35>(taken[35]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall36 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall37 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall38 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall39 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall40 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall41 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
  //  void QWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall42 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(draganddrop)

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall43 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall44 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall44>(taken[44]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall45 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall45>(taken[45]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall46 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall46>(taken[46]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall47 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall47>(taken[47]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

  //  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall48 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall48>(taken[48]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::inputMethodEvent(a0);
  }

  //  bool QWidget::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall49 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall49>(taken[49]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::focusNextPrevChild(next);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall50 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall50>(taken[50]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall51 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall51>(taken[51]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall52 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall52>(taken[52]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall53 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall53>(taken[53]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQPdfPageSelectorSpinBoxCall54 cuteCall = reinterpret_cast<CuteQPdfPageSelectorSpinBoxCall54>(taken[54]);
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
    return cuteClassMeta ? cuteClassMeta : QPdfPageSelectorSpinBox::metaObject();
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
    return QPdfPageSelectorSpinBox::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPdfPageSelectorSpinBox::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QPdfPageSelectorSpinBox10metaObjectEv(
    const QPdfPageSelectorSpinBox *self) {
  return self->metaObject();
}

//  void *QPdfPageSelectorSpinBox::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QPdfPageSelectorSpinBox11qt_metacastEPKc(
    QPdfPageSelectorSpinBox *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPdfPageSelectorSpinBox::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QPdfPageSelectorSpinBox11qt_metacallEN11QMetaObject4CallEiPPv(
    QPdfPageSelectorSpinBox *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QPdfPageSelectorSpinBox::~QPdfPageSelectorSpinBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPdfPageSelectorSpinBoxD1Ev(QPdfPageSelectorSpinBox *self) {
  delete self;
}

//  QPdfDocument *QPdfPageSelectorSpinBox::document() const
extern "C" Q_DECL_EXPORT
QPdfDocument *ritual_ZNK23QPdfPageSelectorSpinBox8documentEv(
    const QPdfPageSelectorSpinBox *self) {
  return self->document();
}

//  void QPdfPageSelectorSpinBox::_q_documentChanged(QPdfDocument *document)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPdfPageSelectorSpinBox18_q_documentChangedEP12QPdfDocument(
    QPdfPageSelectorSpinBox *self,
    QPdfDocument *document) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QPdfPageSelectorSpinBox")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "_q_documentChanged(QPdfDocument *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "_q_documentChanged(QPdfDocument *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&document)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  int QPdfPageSelectorSpinBox::valueFromText(const QString &text) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QPdfPageSelectorSpinBox13valueFromTextERK7QString(
    const QPdfPageSelectorSpinBox *self,
    const QString *text) {
  return self->valueFromText(*text);
}

//  QString QPdfPageSelectorSpinBox::textFromValue(int value) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QPdfPageSelectorSpinBox13textFromValueEi(
    const QPdfPageSelectorSpinBox *self,
    int value) {
  return new QString(self->textFromValue(value));
}

//  QValidator::State QPdfPageSelectorSpinBox::validate(QString &text, int
//      &pos) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_ZNK23QPdfPageSelectorSpinBox8validateER7QStringRi(
    const QPdfPageSelectorSpinBox *self,
    QString *text,
    int *pos) {
  return self->validate(*text, *pos);
}

//  void QPdfPageSelectorSpinBox::documentStatusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPdfPageSelectorSpinBox21documentStatusChangedEv(
    QPdfPageSelectorSpinBox *self) {
  self->documentStatusChanged();
}

//  a Python function taken by a CuteQPdfPageSelectorSpinBox, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPdfPageSelectorSpinBox(
    QPdfPageSelectorSpinBox *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPdfPageSelectorSpinBox *>(self)->take(key, call);
}

//  the method list moc wrote for QPdfPageSelectorSpinBox, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPdfPageSelectorSpinBox() {
  return &QPdfPageSelectorSpinBox::staticMetaObject;
}

//  int QPdfPageSelectorSpinBox::valueFromText(const QString &text) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QPdfPageSelectorSpinBox13valueFromTextERK7QString(
    const QPdfPageSelectorSpinBox *self,
    const QString *text) {
  return static_cast<const OwnQPdfPageSelectorSpinBox *>(self)->OwnQPdfPageSelectorSpinBox::valueFromText(
      *text);
}

//  QString QPdfPageSelectorSpinBox::textFromValue(int value) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK23QPdfPageSelectorSpinBox13textFromValueEi(
    const QPdfPageSelectorSpinBox *self,
    int value) {
  return new QString(
      static_cast<const OwnQPdfPageSelectorSpinBox *>(self)->OwnQPdfPageSelectorSpinBox::textFromValue(
          value));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobjectdefs.h>

//  reads the data member QMetaObject::Connection
//      QPdfPageSelectorSpinBox::m_documentStatusChangedConnection
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_23QPdfPageSelectorSpinBox33m_documentStatusChangedConnection(
    QPdfPageSelectorSpinBox *self) {
  return &self->m_documentStatusChangedConnection;
}

//  writes the data member QMetaObject::Connection
//      QPdfPageSelectorSpinBox::m_documentStatusChangedConnection
extern "C" Q_DECL_EXPORT
void ritual_set_23QPdfPageSelectorSpinBox33m_documentStatusChangedConnection(
    QPdfPageSelectorSpinBox *self,
    const QMetaObject::Connection *value) {
  self->m_documentStatusChangedConnection = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QValidator::State QPdfPageSelectorSpinBox::validate(QString &text, int
//      &pos) const
extern "C" Q_DECL_EXPORT
QValidator::State ritual_own_ZNK23QPdfPageSelectorSpinBox8validateER7QStringRi(
    const QPdfPageSelectorSpinBox *self,
    QString *text,
    int *pos) {
  return static_cast<const OwnQPdfPageSelectorSpinBox *>(self)->OwnQPdfPageSelectorSpinBox::validate(
      *text,
      *pos);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtPdf/qpdfdocument.h>

//  reads the data member QPointer<QPdfDocument>
//      QPdfPageSelectorSpinBox::m_document
extern "C" Q_DECL_EXPORT
QPdfDocument *ritual_get_23QPdfPageSelectorSpinBox10m_document(
    QPdfPageSelectorSpinBox *self) {
  return (self->m_document).data();
}

//  writes the data member QPointer<QPdfDocument>
//      QPdfPageSelectorSpinBox::m_document
extern "C" Q_DECL_EXPORT
void ritual_set_23QPdfPageSelectorSpinBox10m_document(
    QPdfPageSelectorSpinBox *self,
    QPdfDocument *value) {
  self->m_document = QPointer<QPdfDocument>(value);
}
