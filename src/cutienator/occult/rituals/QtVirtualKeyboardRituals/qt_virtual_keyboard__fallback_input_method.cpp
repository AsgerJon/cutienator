//  Written by dev_tooling.RitualGenerator from the records of QtVirtualKeybo
//  ard/6.12.0/QtVirtualKeyboard/private/fallbackinputmethod_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboard_global_p.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/fallbackinputmethod_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>
#include <QtVirtualKeyboard/QVirtualKeyboardInputEngine>
#include <QtCore/QString>

//  A QtVirtualKeyboard::FallbackInputMethod that Python can take functions over in. Every QtVirtualKeyboard::FallbackInputMethod
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QVirtualKeyboardInputEngine::InputMode> * (*CuteQtVirtualKeyboard_FallbackInputMethodCall0)(const void *, const QString *, int *);
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall1)(const void *, const QString *, int, int *);
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall2)(const void *, int, int *);
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall3)(const void *, int, const QString *, int, int *);
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall4)(const void *, int *);
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall5)(const void *, int *);
typedef const QList<QVirtualKeyboardSelectionListModel::Type> * (*CuteQtVirtualKeyboard_FallbackInputMethodCall6)(const void *, int *);
typedef int (*CuteQtVirtualKeyboard_FallbackInputMethodCall7)(const void *, int, int *);
typedef const QVariant * (*CuteQtVirtualKeyboard_FallbackInputMethodCall8)(const void *, int, int, int, int *);
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall9)(const void *, int, int, int *);
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall10)(const void *, int, int, int *);
typedef const QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> * (*CuteQtVirtualKeyboard_FallbackInputMethodCall11)(const void *, int *);
typedef void * (*CuteQtVirtualKeyboard_FallbackInputMethodCall12)(const void *, int, int, const QMap<QString, QVariant> *, const QMap<QString, QVariant> *, int *);
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall13)(const void *, QVirtualKeyboardTrace *, int *);
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall14)(const void *, int, const QVirtualKeyboardInputEngine::ReselectFlags *, int *);
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall15)(const void *, int, int *);
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall16)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtVirtualKeyboard_FallbackInputMethodCall18)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall19)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall20)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtVirtualKeyboard_FallbackInputMethodCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtVirtualKeyboard_FallbackInputMethod : public QtVirtualKeyboard::FallbackInputMethod {
public:
  using QtVirtualKeyboard::FallbackInputMethod::FallbackInputMethod;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod10inputModesERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod12setInputModeERK7QStringN27QVirtualKeyboardInputEngine9InputModeE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod11setTextCaseEN27QVirtualKeyboardInputEngine8TextCaseE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod8keyEventEN2Qt3KeyERK7QString6QFlagsINS0_16KeyboardModifierEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod5resetEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod6updateEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod14selectionListsEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod22selectionListItemCountEN34QVirtualKeyboardSelectionListModel4TypeE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod17selectionListDataEN34QVirtualKeyboardSelectionListModel4TypeEiNS0_4RoleE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod25selectionListItemSelectedEN34QVirtualKeyboardSelectionListModel4TypeEi")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod23selectionListRemoveItemEN34QVirtualKeyboardSelectionListModel4TypeEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QVirtualKeyboardAbstractInputMethod23patternRecognitionModesEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod10traceBeginEiN27QVirtualKeyboardInputEngine22PatternRecognitionModeERK4QMapI7QString8QVariantES7_")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod8traceEndEP21QVirtualKeyboardTrace")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod8reselectEiRK6QFlagsIN27QVirtualKeyboardInputEngine12ReselectFlagEE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod16clickPreeditTextEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod14clearInputModeEv")) {
      taken[16] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QList<QVirtualKeyboardInputEngine::InputMode>
  //      QtVirtualKeyboard::FallbackInputMethod::inputModes(const QString
  //      &locale)
  QList<QVirtualKeyboardInputEngine::InputMode> inputModes(
      const QString &locale) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall0 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall0>(taken[0]);
      const QList<QVirtualKeyboardInputEngine::InputMode> * cuteGiven = cuteCall(this, &locale, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QtVirtualKeyboard::FallbackInputMethod::inputModes(locale);
  }

  //  bool QtVirtualKeyboard::FallbackInputMethod::setInputMode(const
  //      QString &locale, QVirtualKeyboardInputEngine::InputMode
  //      inputMode)
  bool setInputMode(
      const QString &locale,
      QVirtualKeyboardInputEngine::InputMode inputMode) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall1 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &locale, static_cast<int>(inputMode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QtVirtualKeyboard::FallbackInputMethod::setInputMode(locale, inputMode);
  }

  //  bool QtVirtualKeyboard::FallbackInputMethod::setTextCase(QVirtualKeyb
  //      oardInputEngine::TextCase textCase)
  bool setTextCase(QVirtualKeyboardInputEngine::TextCase textCase) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall2 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, static_cast<int>(textCase), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QtVirtualKeyboard::FallbackInputMethod::setTextCase(textCase);
  }

  //  bool QtVirtualKeyboard::FallbackInputMethod::keyEvent(Qt::Key key,
  //      const QString &text, Qt::KeyboardModifiers modifiers)
  bool keyEvent(
      Qt::Key key,
      const QString &text,
      Qt::KeyboardModifiers modifiers) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall3 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, static_cast<int>(key), &text, static_cast<int>(modifiers.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QtVirtualKeyboard::FallbackInputMethod::keyEvent(key, text, modifiers);
  }

  //  void QtVirtualKeyboard::FallbackInputMethod::reset()
  void reset() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall4 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QtVirtualKeyboard::FallbackInputMethod::reset();
  }

  //  void QtVirtualKeyboard::FallbackInputMethod::update()
  void update() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall5 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QtVirtualKeyboard::FallbackInputMethod::update();
  }

  //  QList<QVirtualKeyboardSelectionListModel::Type>
  //      QVirtualKeyboardAbstractInputMethod::selectionLists()
  QList<QVirtualKeyboardSelectionListModel::Type> selectionLists() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall6 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall6>(taken[6]);
      const QList<QVirtualKeyboardSelectionListModel::Type> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::selectionLists();
  }

  //  int QVirtualKeyboardAbstractInputMethod::selectionListItemCount(QVirt
  //      ualKeyboardSelectionListModel::Type type)
  int selectionListItemCount(
      QVirtualKeyboardSelectionListModel::Type type) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall7 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall7>(taken[7]);
      int cuteGiven = cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::selectionListItemCount(type);
  }

  //  QVariant QVirtualKeyboardAbstractInputMethod::selectionListData(QVirt
  //      ualKeyboardSelectionListModel::Type type, int index,
  //      QVirtualKeyboardSelectionListModel::Role role)
  QVariant selectionListData(
      QVirtualKeyboardSelectionListModel::Type type,
      int index,
      QVirtualKeyboardSelectionListModel::Role role) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall8 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall8>(taken[8]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(type), index, static_cast<int>(role), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::selectionListData(type, index, role);
  }

  //  void QVirtualKeyboardAbstractInputMethod::selectionListItemSelected(Q
  //      VirtualKeyboardSelectionListModel::Type type, int index)
  void selectionListItemSelected(
      QVirtualKeyboardSelectionListModel::Type type,
      int index) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall9 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall9>(taken[9]);
      cuteCall(this, static_cast<int>(type), index, &cuteHandled);
      if (cuteHandled) return;
    }
    QVirtualKeyboardAbstractInputMethod::selectionListItemSelected(type, index);
  }

  //  bool QVirtualKeyboardAbstractInputMethod::selectionListRemoveItem(QVi
  //      rtualKeyboardSelectionListModel::Type type, int index)
  bool selectionListRemoveItem(
      QVirtualKeyboardSelectionListModel::Type type,
      int index) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall10 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, static_cast<int>(type), index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::selectionListRemoveItem(type, index);
  }

  //  QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>
  //      QVirtualKeyboardAbstractInputMethod::patternRecognitionModes()
  //      const
  QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> patternRecognitionModes() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall11 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall11>(taken[11]);
      const QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::patternRecognitionModes();
  }

  //  QVirtualKeyboardTrace
  //      *QVirtualKeyboardAbstractInputMethod::traceBegin(int traceId,
  //      QVirtualKeyboardInputEngine::PatternRecognitionMode
  //      patternRecognitionMode, const QVariantMap
  //      &traceCaptureDeviceInfo, const QVariantMap &traceScreenInfo)
  QVirtualKeyboardTrace *traceBegin(
      int traceId,
      QVirtualKeyboardInputEngine::PatternRecognitionMode patternRecognitionMode,
      const QVariantMap &traceCaptureDeviceInfo,
      const QVariantMap &traceScreenInfo) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall12 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, traceId, static_cast<int>(patternRecognitionMode), &traceCaptureDeviceInfo, &traceScreenInfo, &cuteHandled);
      if (cuteHandled) return static_cast<QVirtualKeyboardTrace *>(cuteGiven);
    }
    return QVirtualKeyboardAbstractInputMethod::traceBegin(traceId, patternRecognitionMode, traceCaptureDeviceInfo, traceScreenInfo);
  }

  //  bool
  //      QVirtualKeyboardAbstractInputMethod::traceEnd(QVirtualKeyboardTra
  //      ce *trace)
  bool traceEnd(QVirtualKeyboardTrace *trace) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall13 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, trace, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::traceEnd(trace);
  }

  //  bool QVirtualKeyboardAbstractInputMethod::reselect(int
  //      cursorPosition, const QVirtualKeyboardInputEngine::ReselectFlags
  //      &reselectFlags)
  bool reselect(
      int cursorPosition,
      const QVirtualKeyboardInputEngine::ReselectFlags &reselectFlags) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall14 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, cursorPosition, &reselectFlags, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::reselect(cursorPosition, reselectFlags);
  }

  //  bool QVirtualKeyboardAbstractInputMethod::clickPreeditText(int
  //      cursorPosition)
  bool clickPreeditText(int cursorPosition) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall15 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, cursorPosition, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::clickPreeditText(cursorPosition);
  }

  //  void QVirtualKeyboardAbstractInputMethod::clearInputMode()
  void clearInputMode() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall16 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall16>(taken[16]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QVirtualKeyboardAbstractInputMethod::clearInputMode();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall17 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall18 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall19 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall20 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall21 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall22 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall22>(taken[22]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQtVirtualKeyboard_FallbackInputMethodCall23 cuteCall = reinterpret_cast<CuteQtVirtualKeyboard_FallbackInputMethodCall23>(taken[23]);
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
    return cuteClassMeta ? cuteClassMeta : QtVirtualKeyboard::FallbackInputMethod::metaObject();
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
    return QtVirtualKeyboard::FallbackInputMethod::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QtVirtualKeyboard::FallbackInputMethod::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QtVirtualKeyboard19FallbackInputMethod10metaObjectEv(
    const QtVirtualKeyboard::FallbackInputMethod *self) {
  return self->metaObject();
}

//  void *QtVirtualKeyboard::FallbackInputMethod::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QtVirtualKeyboard19FallbackInputMethod11qt_metacastEPKc(
    QtVirtualKeyboard::FallbackInputMethod *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QtVirtualKeyboard::FallbackInputMethod::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QtVirtualKeyboard19FallbackInputMethod11qt_metacallEN11QMetaObject4CallEiPPv(
    QtVirtualKeyboard::FallbackInputMethod *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QtVirtualKeyboard::FallbackInputMethod::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QtVirtualKeyboard19FallbackInputMethod2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QtVirtualKeyboard::FallbackInputMethod::tr(s, c, n));
}

//  QtVirtualKeyboard::FallbackInputMethod::FallbackInputMethod(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QtVirtualKeyboard::FallbackInputMethod *ritual_ZN17QtVirtualKeyboard19FallbackInputMethodC1EP7QObject(
    QObject *parent) {
  return new CuteQtVirtualKeyboard_FallbackInputMethod(parent);
}

//  QList<QVirtualKeyboardInputEngine::InputMode>
//      QtVirtualKeyboard::FallbackInputMethod::inputModes(const QString
//      &locale)
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardInputEngine::InputMode> *ritual_ZN17QtVirtualKeyboard19FallbackInputMethod10inputModesERK7QString(
    QtVirtualKeyboard::FallbackInputMethod *self,
    const QString *locale) {
  return new QList<QVirtualKeyboardInputEngine::InputMode>(
      self->inputModes(
          *locale));
}

//  bool QtVirtualKeyboard::FallbackInputMethod::setInputMode(const QString
//      &locale, QVirtualKeyboardInputEngine::InputMode inputMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QtVirtualKeyboard19FallbackInputMethod12setInputModeERK7QStringN27QVirtualKeyboardInputEngine9InputModeE(
    QtVirtualKeyboard::FallbackInputMethod *self,
    const QString *locale,
    QVirtualKeyboardInputEngine::InputMode inputMode) {
  return self->setInputMode(*locale, inputMode);
}

//  bool QtVirtualKeyboard::FallbackInputMethod::setTextCase(QVirtualKeyboard
//      InputEngine::TextCase textCase)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QtVirtualKeyboard19FallbackInputMethod11setTextCaseEN27QVirtualKeyboardInputEngine8TextCaseE(
    QtVirtualKeyboard::FallbackInputMethod *self,
    QVirtualKeyboardInputEngine::TextCase textCase) {
  return self->setTextCase(textCase);
}

//  bool QtVirtualKeyboard::FallbackInputMethod::keyEvent(Qt::Key key, const
//      QString &text, Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QtVirtualKeyboard19FallbackInputMethod8keyEventEN2Qt3KeyERK7QString6QFlagsINS1_16KeyboardModifierEE(
    QtVirtualKeyboard::FallbackInputMethod *self,
    Qt::Key key,
    const QString *text,
    int modifiers) {
  return self->keyEvent(
      key,
      *text,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  void QtVirtualKeyboard::FallbackInputMethod::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard19FallbackInputMethod5resetEv(
    QtVirtualKeyboard::FallbackInputMethod *self) {
  self->reset();
}

//  void QtVirtualKeyboard::FallbackInputMethod::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtVirtualKeyboard19FallbackInputMethod6updateEv(
    QtVirtualKeyboard::FallbackInputMethod *self) {
  self->update();
}

//  a Python function taken by a CuteQtVirtualKeyboard_FallbackInputMethod,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtVirtualKeyboard_FallbackInputMethod(
    QtVirtualKeyboard::FallbackInputMethod *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtVirtualKeyboard_FallbackInputMethod *>(self)->take(key, call);
}

//  the method list moc wrote for QtVirtualKeyboard::FallbackInputMethod, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtVirtualKeyboard_FallbackInputMethod() {
  return &QtVirtualKeyboard::FallbackInputMethod::staticMetaObject;
}

//  bool QtVirtualKeyboard::FallbackInputMethod::setInputMode(const QString
//      &locale, QVirtualKeyboardInputEngine::InputMode inputMode)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QtVirtualKeyboard19FallbackInputMethod12setInputModeERK7QStringN27QVirtualKeyboardInputEngine9InputModeE(
    QtVirtualKeyboard::FallbackInputMethod *self,
    const QString *locale,
    QVirtualKeyboardInputEngine::InputMode inputMode) {
  return self->QtVirtualKeyboard::FallbackInputMethod::setInputMode(
      *locale,
      inputMode);
}

//  bool QtVirtualKeyboard::FallbackInputMethod::setTextCase(QVirtualKeyboard
//      InputEngine::TextCase textCase)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QtVirtualKeyboard19FallbackInputMethod11setTextCaseEN27QVirtualKeyboardInputEngine8TextCaseE(
    QtVirtualKeyboard::FallbackInputMethod *self,
    QVirtualKeyboardInputEngine::TextCase textCase) {
  return self->QtVirtualKeyboard::FallbackInputMethod::setTextCase(textCase);
}

//  bool QtVirtualKeyboard::FallbackInputMethod::keyEvent(Qt::Key key, const
//      QString &text, Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QtVirtualKeyboard19FallbackInputMethod8keyEventEN2Qt3KeyERK7QString6QFlagsINS1_16KeyboardModifierEE(
    QtVirtualKeyboard::FallbackInputMethod *self,
    Qt::Key key,
    const QString *text,
    int modifiers) {
  return self->QtVirtualKeyboard::FallbackInputMethod::keyEvent(
      key,
      *text,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  void QtVirtualKeyboard::FallbackInputMethod::reset()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard19FallbackInputMethod5resetEv(
    QtVirtualKeyboard::FallbackInputMethod *self) {
  self->QtVirtualKeyboard::FallbackInputMethod::reset();
}

//  void QtVirtualKeyboard::FallbackInputMethod::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QtVirtualKeyboard19FallbackInputMethod6updateEv(
    QtVirtualKeyboard::FallbackInputMethod *self) {
  self->QtVirtualKeyboard::FallbackInputMethod::update();
}

//  a QList<QVirtualKeyboardInputEngine::InputMode> a ritual of
//      QtVirtualKeyboard::FallbackInputMethod gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtVirtualKeyboard_FallbackInputMethod__QList_QVirtualKeyboardInputEngine_InputMode(
    QList<QVirtualKeyboardInputEngine::InputMode> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QVirtualKeyboardInputEngine::InputMode>
//      QtVirtualKeyboard::FallbackInputMethod::inputModes(const QString
//      &locale)
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardInputEngine::InputMode> *ritual_own_ZN17QtVirtualKeyboard19FallbackInputMethod10inputModesERK7QString(
    QtVirtualKeyboard::FallbackInputMethod *self,
    const QString *locale) {
  return new QList<QVirtualKeyboardInputEngine::InputMode>(
      self->QtVirtualKeyboard::FallbackInputMethod::inputModes(
          *locale));
}
