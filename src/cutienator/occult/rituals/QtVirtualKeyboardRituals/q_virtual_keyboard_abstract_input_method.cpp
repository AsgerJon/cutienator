//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/qvirtualkeyboardabstractinputmethod.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#include <QtVirtualKeyboard/qvirtualkeyboardabstractinputmethod.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QList>
#include <QtVirtualKeyboard/QVirtualKeyboardInputEngine>
#include <QtCore/QString>
#include <QtVirtualKeyboard/QVirtualKeyboardSelectionListModel>

//  A QVirtualKeyboardAbstractInputMethod that Python can take functions over in. Every QVirtualKeyboardAbstractInputMethod
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QVirtualKeyboardInputEngine::InputMode> * (*CuteQVirtualKeyboardAbstractInputMethodCall0)(const void *, const QString *, int *);
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall1)(const void *, const QString *, int, int *);
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall2)(const void *, int, int *);
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall3)(const void *, int, const QString *, int, int *);
typedef const QList<QVirtualKeyboardSelectionListModel::Type> * (*CuteQVirtualKeyboardAbstractInputMethodCall4)(const void *, int *);
typedef int (*CuteQVirtualKeyboardAbstractInputMethodCall5)(const void *, int, int *);
typedef const QVariant * (*CuteQVirtualKeyboardAbstractInputMethodCall6)(const void *, int, int, int, int *);
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall7)(const void *, int, int, int *);
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall8)(const void *, int, int, int *);
typedef const QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> * (*CuteQVirtualKeyboardAbstractInputMethodCall9)(const void *, int *);
typedef void * (*CuteQVirtualKeyboardAbstractInputMethodCall10)(const void *, int, int, const QMap<QString, QVariant> *, const QMap<QString, QVariant> *, int *);
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall11)(const void *, QVirtualKeyboardTrace *, int *);
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall12)(const void *, int, const QVirtualKeyboardInputEngine::ReselectFlags *, int *);
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall13)(const void *, int, int *);
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall14)(const void *, int *);
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall15)(const void *, int *);
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall16)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardAbstractInputMethodCall18)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall19)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall20)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardAbstractInputMethodCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVirtualKeyboardAbstractInputMethod : public QVirtualKeyboardAbstractInputMethod {
public:
  using QVirtualKeyboardAbstractInputMethod::QVirtualKeyboardAbstractInputMethod;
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
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod14selectionListsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod22selectionListItemCountEN34QVirtualKeyboardSelectionListModel4TypeE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod17selectionListDataEN34QVirtualKeyboardSelectionListModel4TypeEiNS0_4RoleE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod25selectionListItemSelectedEN34QVirtualKeyboardSelectionListModel4TypeEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod23selectionListRemoveItemEN34QVirtualKeyboardSelectionListModel4TypeEi")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QVirtualKeyboardAbstractInputMethod23patternRecognitionModesEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod10traceBeginEiN27QVirtualKeyboardInputEngine22PatternRecognitionModeERK4QMapI7QString8QVariantES7_")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod8traceEndEP21QVirtualKeyboardTrace")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod8reselectEiRK6QFlagsIN27QVirtualKeyboardInputEngine12ReselectFlagEE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod16clickPreeditTextEi")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod5resetEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QVirtualKeyboardAbstractInputMethod6updateEv")) {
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
  //      QVirtualKeyboardAbstractInputMethod::inputModes(const QString
  //      &locale)
  QList<QVirtualKeyboardInputEngine::InputMode> inputModes(
      const QString &locale) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall0 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall0>(taken[0]);
      const QList<QVirtualKeyboardInputEngine::InputMode> * cuteGiven = cuteCall(this, &locale, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QVirtualKeyboardInputEngine::InputMode>();
  }

  //  bool QVirtualKeyboardAbstractInputMethod::setInputMode(const QString
  //      &locale, QVirtualKeyboardInputEngine::InputMode inputMode)
  bool setInputMode(
      const QString &locale,
      QVirtualKeyboardInputEngine::InputMode inputMode) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall1 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &locale, static_cast<int>(inputMode), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QVirtualKeyboardAbstractInputMethod::setTextCase(QVirtualKeyboar
  //      dInputEngine::TextCase textCase)
  bool setTextCase(QVirtualKeyboardInputEngine::TextCase textCase) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall2 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, static_cast<int>(textCase), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QVirtualKeyboardAbstractInputMethod::keyEvent(Qt::Key key, const
  //      QString &text, Qt::KeyboardModifiers modifiers)
  bool keyEvent(
      Qt::Key key,
      const QString &text,
      Qt::KeyboardModifiers modifiers) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall3 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, static_cast<int>(key), &text, static_cast<int>(modifiers.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QList<QVirtualKeyboardSelectionListModel::Type>
  //      QVirtualKeyboardAbstractInputMethod::selectionLists()
  QList<QVirtualKeyboardSelectionListModel::Type> selectionLists() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall4 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall4>(taken[4]);
      const QList<QVirtualKeyboardSelectionListModel::Type> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::selectionLists();
  }

  //  int QVirtualKeyboardAbstractInputMethod::selectionListItemCount(QVirt
  //      ualKeyboardSelectionListModel::Type type)
  int selectionListItemCount(
      QVirtualKeyboardSelectionListModel::Type type) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall5 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall5>(taken[5]);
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
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall6 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall7 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall8 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, static_cast<int>(type), index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::selectionListRemoveItem(type, index);
  }

  //  QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>
  //      QVirtualKeyboardAbstractInputMethod::patternRecognitionModes()
  //      const
  QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> patternRecognitionModes() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall9 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall10 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, traceId, static_cast<int>(patternRecognitionMode), &traceCaptureDeviceInfo, &traceScreenInfo, &cuteHandled);
      if (cuteHandled) return static_cast<QVirtualKeyboardTrace *>(cuteGiven);
    }
    return QVirtualKeyboardAbstractInputMethod::traceBegin(traceId, patternRecognitionMode, traceCaptureDeviceInfo, traceScreenInfo);
  }

  //  bool
  //      QVirtualKeyboardAbstractInputMethod::traceEnd(QVirtualKeyboardTra
  //      ce *trace)
  bool traceEnd(QVirtualKeyboardTrace *trace) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall11 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall12 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, cursorPosition, &reselectFlags, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::reselect(cursorPosition, reselectFlags);
  }

  //  bool QVirtualKeyboardAbstractInputMethod::clickPreeditText(int
  //      cursorPosition)
  bool clickPreeditText(int cursorPosition) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall13 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, cursorPosition, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardAbstractInputMethod::clickPreeditText(cursorPosition);
  }

  //  void QVirtualKeyboardAbstractInputMethod::reset()
  void reset() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall14 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall14>(taken[14]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QVirtualKeyboardAbstractInputMethod::reset();
  }

  //  void QVirtualKeyboardAbstractInputMethod::update()
  void update() override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall15 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall15>(taken[15]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QVirtualKeyboardAbstractInputMethod::update();
  }

  //  void QVirtualKeyboardAbstractInputMethod::clearInputMode()
  void clearInputMode() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardAbstractInputMethodCall16 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall16>(taken[16]);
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
      CuteQVirtualKeyboardAbstractInputMethodCall17 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall17>(taken[17]);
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
      CuteQVirtualKeyboardAbstractInputMethodCall18 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall18>(taken[18]);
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
      CuteQVirtualKeyboardAbstractInputMethodCall19 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall19>(taken[19]);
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
      CuteQVirtualKeyboardAbstractInputMethodCall20 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall20>(taken[20]);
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
      CuteQVirtualKeyboardAbstractInputMethodCall21 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall21>(taken[21]);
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
      CuteQVirtualKeyboardAbstractInputMethodCall22 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall22>(taken[22]);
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
      CuteQVirtualKeyboardAbstractInputMethodCall23 cuteCall = reinterpret_cast<CuteQVirtualKeyboardAbstractInputMethodCall23>(taken[23]);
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
    return cuteClassMeta ? cuteClassMeta : QVirtualKeyboardAbstractInputMethod::metaObject();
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
    return QVirtualKeyboardAbstractInputMethod::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVirtualKeyboardAbstractInputMethod::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK35QVirtualKeyboardAbstractInputMethod10metaObjectEv(
    const QVirtualKeyboardAbstractInputMethod *self) {
  return self->metaObject();
}

//  void *QVirtualKeyboardAbstractInputMethod::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN35QVirtualKeyboardAbstractInputMethod11qt_metacastEPKc(
    QVirtualKeyboardAbstractInputMethod *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVirtualKeyboardAbstractInputMethod::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN35QVirtualKeyboardAbstractInputMethod11qt_metacallEN11QMetaObject4CallEiPPv(
    QVirtualKeyboardAbstractInputMethod *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVirtualKeyboardAbstractInputMethod::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN35QVirtualKeyboardAbstractInputMethod2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVirtualKeyboardAbstractInputMethod::tr(s, c, n));
}

//  QVirtualKeyboardAbstractInputMethodPrivate
//      *QVirtualKeyboardAbstractInputMethod::d_func()
extern "C" Q_DECL_EXPORT
QVirtualKeyboardAbstractInputMethodPrivate *ritual_ZN35QVirtualKeyboardAbstractInputMethod6d_funcEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  return self->d_func();
}

//  const QVirtualKeyboardAbstractInputMethodPrivate
//      *QVirtualKeyboardAbstractInputMethod::d_func() const
extern "C" Q_DECL_EXPORT
const QVirtualKeyboardAbstractInputMethodPrivate *ritual_ZNK35QVirtualKeyboardAbstractInputMethod6d_funcEv(
    const QVirtualKeyboardAbstractInputMethod *self) {
  return self->d_func();
}

//  void QVirtualKeyboardAbstractInputMethod::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod22qt_qmlMarker_anonymousEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  self->qt_qmlMarker_anonymous();
}

//  QVirtualKeyboardAbstractInputMethod::~QVirtualKeyboardAbstractInputMethod
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethodD1Ev(
    QVirtualKeyboardAbstractInputMethod *self) {
  delete self;
}

//  QVirtualKeyboardInputContext
//      *QVirtualKeyboardAbstractInputMethod::inputContext() const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContext *ritual_ZNK35QVirtualKeyboardAbstractInputMethod12inputContextEv(
    const QVirtualKeyboardAbstractInputMethod *self) {
  return self->inputContext();
}

//  QVirtualKeyboardInputEngine
//      *QVirtualKeyboardAbstractInputMethod::inputEngine() const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEngine *ritual_ZNK35QVirtualKeyboardAbstractInputMethod11inputEngineEv(
    const QVirtualKeyboardAbstractInputMethod *self) {
  return self->inputEngine();
}

//  QList<QVirtualKeyboardInputEngine::InputMode>
//      QVirtualKeyboardAbstractInputMethod::inputModes(const QString
//      &locale)
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardInputEngine::InputMode> *ritual_ZN35QVirtualKeyboardAbstractInputMethod10inputModesERK7QString(
    QVirtualKeyboardAbstractInputMethod *self,
    const QString *locale) {
  return new QList<QVirtualKeyboardInputEngine::InputMode>(
      self->inputModes(
          *locale));
}

//  bool QVirtualKeyboardAbstractInputMethod::setInputMode(const QString
//      &locale, QVirtualKeyboardInputEngine::InputMode inputMode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardAbstractInputMethod12setInputModeERK7QStringN27QVirtualKeyboardInputEngine9InputModeE(
    QVirtualKeyboardAbstractInputMethod *self,
    const QString *locale,
    QVirtualKeyboardInputEngine::InputMode inputMode) {
  return self->setInputMode(*locale, inputMode);
}

//  bool QVirtualKeyboardAbstractInputMethod::setTextCase(QVirtualKeyboardInp
//      utEngine::TextCase textCase)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardAbstractInputMethod11setTextCaseEN27QVirtualKeyboardInputEngine8TextCaseE(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardInputEngine::TextCase textCase) {
  return self->setTextCase(textCase);
}

//  bool QVirtualKeyboardAbstractInputMethod::keyEvent(Qt::Key key, const
//      QString &text, Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardAbstractInputMethod8keyEventEN2Qt3KeyERK7QString6QFlagsINS0_16KeyboardModifierEE(
    QVirtualKeyboardAbstractInputMethod *self,
    Qt::Key key,
    const QString *text,
    int modifiers) {
  return self->keyEvent(
      key,
      *text,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  QList<QVirtualKeyboardSelectionListModel::Type>
//      QVirtualKeyboardAbstractInputMethod::selectionLists()
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardSelectionListModel::Type> *ritual_ZN35QVirtualKeyboardAbstractInputMethod14selectionListsEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  return new QList<QVirtualKeyboardSelectionListModel::Type>(
      self->selectionLists());
}

//  int QVirtualKeyboardAbstractInputMethod::selectionListItemCount(QVirtualK
//      eyboardSelectionListModel::Type type)
extern "C" Q_DECL_EXPORT
int ritual_ZN35QVirtualKeyboardAbstractInputMethod22selectionListItemCountEN34QVirtualKeyboardSelectionListModel4TypeE(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type) {
  return self->selectionListItemCount(type);
}

//  QVariant QVirtualKeyboardAbstractInputMethod::selectionListData(QVirtualK
//      eyboardSelectionListModel::Type type, int index,
//      QVirtualKeyboardSelectionListModel::Role role)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN35QVirtualKeyboardAbstractInputMethod17selectionListDataEN34QVirtualKeyboardSelectionListModel4TypeEiNS0_4RoleE(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type,
    int index,
    QVirtualKeyboardSelectionListModel::Role role) {
  return new QVariant(self->selectionListData(type, index, role));
}

//  void QVirtualKeyboardAbstractInputMethod::selectionListItemSelected(QVirt
//      ualKeyboardSelectionListModel::Type type, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod25selectionListItemSelectedEN34QVirtualKeyboardSelectionListModel4TypeEi(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type,
    int index) {
  self->selectionListItemSelected(type, index);
}

//  bool QVirtualKeyboardAbstractInputMethod::selectionListRemoveItem(QVirtua
//      lKeyboardSelectionListModel::Type type, int index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardAbstractInputMethod23selectionListRemoveItemEN34QVirtualKeyboardSelectionListModel4TypeEi(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type,
    int index) {
  return self->selectionListRemoveItem(type, index);
}

//  QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>
//      QVirtualKeyboardAbstractInputMethod::patternRecognitionModes() const
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> *ritual_ZNK35QVirtualKeyboardAbstractInputMethod23patternRecognitionModesEv(
    const QVirtualKeyboardAbstractInputMethod *self) {
  return new QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>(
      self->patternRecognitionModes());
}

//  QVirtualKeyboardTrace
//      *QVirtualKeyboardAbstractInputMethod::traceBegin(int traceId,
//      QVirtualKeyboardInputEngine::PatternRecognitionMode
//      patternRecognitionMode, const QVariantMap &traceCaptureDeviceInfo,
//      const QVariantMap &traceScreenInfo)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardTrace *ritual_ZN35QVirtualKeyboardAbstractInputMethod10traceBeginEiN27QVirtualKeyboardInputEngine22PatternRecognitionModeERK4QMapI7QString8QVariantES7_(
    QVirtualKeyboardAbstractInputMethod *self,
    int traceId,
    QVirtualKeyboardInputEngine::PatternRecognitionMode patternRecognitionMode,
    const QMap<QString, QVariant> *traceCaptureDeviceInfo,
    const QMap<QString, QVariant> *traceScreenInfo) {
  return self->traceBegin(
      traceId,
      patternRecognitionMode,
      *traceCaptureDeviceInfo,
      *traceScreenInfo);
}

//  bool QVirtualKeyboardAbstractInputMethod::traceEnd(QVirtualKeyboardTrace
//      *trace)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardAbstractInputMethod8traceEndEP21QVirtualKeyboardTrace(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardTrace *trace) {
  return self->traceEnd(trace);
}

//  bool QVirtualKeyboardAbstractInputMethod::reselect(int cursorPosition,
//      const QVirtualKeyboardInputEngine::ReselectFlags &reselectFlags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardAbstractInputMethod8reselectEiRK6QFlagsIN27QVirtualKeyboardInputEngine12ReselectFlagEE(
    QVirtualKeyboardAbstractInputMethod *self,
    int cursorPosition,
    const QVirtualKeyboardInputEngine::ReselectFlags *reselectFlags) {
  return self->reselect(cursorPosition, *reselectFlags);
}

//  bool QVirtualKeyboardAbstractInputMethod::clickPreeditText(int
//      cursorPosition)
extern "C" Q_DECL_EXPORT
bool ritual_ZN35QVirtualKeyboardAbstractInputMethod16clickPreeditTextEi(
    QVirtualKeyboardAbstractInputMethod *self,
    int cursorPosition) {
  return self->clickPreeditText(cursorPosition);
}

//  void QVirtualKeyboardAbstractInputMethod::selectionListChanged(QVirtualKe
//      yboardSelectionListModel::Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod20selectionListChangedEN34QVirtualKeyboardSelectionListModel4TypeE(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type) {
  self->selectionListChanged(type);
}

//  void QVirtualKeyboardAbstractInputMethod::selectionListActiveItemChanged(
//      QVirtualKeyboardSelectionListModel::Type type, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod30selectionListActiveItemChangedEN34QVirtualKeyboardSelectionListModel4TypeEi(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type,
    int index) {
  self->selectionListActiveItemChanged(type, index);
}

//  void QVirtualKeyboardAbstractInputMethod::selectionListsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod21selectionListsChangedEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  self->selectionListsChanged();
}

//  void QVirtualKeyboardAbstractInputMethod::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod5resetEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  self->reset();
}

//  void QVirtualKeyboardAbstractInputMethod::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod6updateEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  self->update();
}

//  void QVirtualKeyboardAbstractInputMethod::clearInputMode()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod14clearInputModeEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  self->clearInputMode();
}

//  void QVirtualKeyboardAbstractInputMethod::setInputEngine(QVirtualKeyboard
//      InputEngine *inputEngine)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QVirtualKeyboardAbstractInputMethod14setInputEngineEP27QVirtualKeyboardInputEngine(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardInputEngine *inputEngine) {
  self->setInputEngine(inputEngine);
}

//  a Python function taken by a CuteQVirtualKeyboardAbstractInputMethod, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVirtualKeyboardAbstractInputMethod(
    QVirtualKeyboardAbstractInputMethod *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVirtualKeyboardAbstractInputMethod *>(self)->take(key, call);
}

//  the method list moc wrote for QVirtualKeyboardAbstractInputMethod, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVirtualKeyboardAbstractInputMethod() {
  return &QVirtualKeyboardAbstractInputMethod::staticMetaObject;
}

//  int QVirtualKeyboardAbstractInputMethod::selectionListItemCount(QVirtualK
//      eyboardSelectionListModel::Type type)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN35QVirtualKeyboardAbstractInputMethod22selectionListItemCountEN34QVirtualKeyboardSelectionListModel4TypeE(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type) {
  return self->QVirtualKeyboardAbstractInputMethod::selectionListItemCount(
      type);
}

//  QVariant QVirtualKeyboardAbstractInputMethod::selectionListData(QVirtualK
//      eyboardSelectionListModel::Type type, int index,
//      QVirtualKeyboardSelectionListModel::Role role)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN35QVirtualKeyboardAbstractInputMethod17selectionListDataEN34QVirtualKeyboardSelectionListModel4TypeEiNS0_4RoleE(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type,
    int index,
    QVirtualKeyboardSelectionListModel::Role role) {
  return new QVariant(
      self->QVirtualKeyboardAbstractInputMethod::selectionListData(
          type,
          index,
          role));
}

//  void QVirtualKeyboardAbstractInputMethod::selectionListItemSelected(QVirt
//      ualKeyboardSelectionListModel::Type type, int index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN35QVirtualKeyboardAbstractInputMethod25selectionListItemSelectedEN34QVirtualKeyboardSelectionListModel4TypeEi(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type,
    int index) {
  self->QVirtualKeyboardAbstractInputMethod::selectionListItemSelected(
      type,
      index);
}

//  bool QVirtualKeyboardAbstractInputMethod::selectionListRemoveItem(QVirtua
//      lKeyboardSelectionListModel::Type type, int index)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN35QVirtualKeyboardAbstractInputMethod23selectionListRemoveItemEN34QVirtualKeyboardSelectionListModel4TypeEi(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardSelectionListModel::Type type,
    int index) {
  return self->QVirtualKeyboardAbstractInputMethod::selectionListRemoveItem(
      type,
      index);
}

//  bool QVirtualKeyboardAbstractInputMethod::traceEnd(QVirtualKeyboardTrace
//      *trace)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN35QVirtualKeyboardAbstractInputMethod8traceEndEP21QVirtualKeyboardTrace(
    QVirtualKeyboardAbstractInputMethod *self,
    QVirtualKeyboardTrace *trace) {
  return self->QVirtualKeyboardAbstractInputMethod::traceEnd(trace);
}

//  bool QVirtualKeyboardAbstractInputMethod::clickPreeditText(int
//      cursorPosition)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN35QVirtualKeyboardAbstractInputMethod16clickPreeditTextEi(
    QVirtualKeyboardAbstractInputMethod *self,
    int cursorPosition) {
  return self->QVirtualKeyboardAbstractInputMethod::clickPreeditText(
      cursorPosition);
}

//  void QVirtualKeyboardAbstractInputMethod::reset()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN35QVirtualKeyboardAbstractInputMethod5resetEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  self->QVirtualKeyboardAbstractInputMethod::reset();
}

//  void QVirtualKeyboardAbstractInputMethod::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN35QVirtualKeyboardAbstractInputMethod6updateEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  self->QVirtualKeyboardAbstractInputMethod::update();
}

//  void QVirtualKeyboardAbstractInputMethod::clearInputMode()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN35QVirtualKeyboardAbstractInputMethod14clearInputModeEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  self->QVirtualKeyboardAbstractInputMethod::clearInputMode();
}

//  a QList<QVirtualKeyboardInputEngine::InputMode> a ritual of
//      QVirtualKeyboardAbstractInputMethod gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVirtualKeyboardAbstractInputMethod__QList_QVirtualKeyboardInputEngine_InputMode(
    QList<QVirtualKeyboardInputEngine::InputMode> *self) {
  delete self;
}

//  a QList<QVirtualKeyboardSelectionListModel::Type> a ritual of
//      QVirtualKeyboardAbstractInputMethod gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVirtualKeyboardAbstractInputMethod__QList_QVirtualKeyboardSelectionListModel_Type(
    QList<QVirtualKeyboardSelectionListModel::Type> *self) {
  delete self;
}

//  a QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> a ritual of
//      QVirtualKeyboardAbstractInputMethod gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVirtualKeyboardAbstractInputMethod__QList_QVirtualKeyboardInputEngine_PatternRecognitionMode(
    QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QVirtualKeyboardAbstractInputMethod::reselect(int cursorPosition,
//      const QVirtualKeyboardInputEngine::ReselectFlags &reselectFlags)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN35QVirtualKeyboardAbstractInputMethod8reselectEiRK6QFlagsIN27QVirtualKeyboardInputEngine12ReselectFlagEE(
    QVirtualKeyboardAbstractInputMethod *self,
    int cursorPosition,
    const QVirtualKeyboardInputEngine::ReselectFlags *reselectFlags) {
  return self->QVirtualKeyboardAbstractInputMethod::reselect(
      cursorPosition,
      *reselectFlags);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QVirtualKeyboardAbstractInputMethod::QVirtualKeyboardAbstractInputMethod(
//      QVirtualKeyboardAbstractInputMethodPrivate &dd, QObject *parent)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardAbstractInputMethod *ritual_ZN35QVirtualKeyboardAbstractInputMethodC1ER42QVirtualKeyboardAbstractInputMethodPrivateP7QObject(
    QVirtualKeyboardAbstractInputMethodPrivate *dd,
    QObject *parent) {
  return new CuteQVirtualKeyboardAbstractInputMethod(*dd, parent);
}

//  QVirtualKeyboardAbstractInputMethod::QVirtualKeyboardAbstractInputMethod(
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardAbstractInputMethod *ritual_ZN35QVirtualKeyboardAbstractInputMethodC1EP7QObject(
    QObject *parent) {
  return new CuteQVirtualKeyboardAbstractInputMethod(parent);
}

//  QList<QVirtualKeyboardSelectionListModel::Type>
//      QVirtualKeyboardAbstractInputMethod::selectionLists()
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardSelectionListModel::Type> *ritual_own_ZN35QVirtualKeyboardAbstractInputMethod14selectionListsEv(
    QVirtualKeyboardAbstractInputMethod *self) {
  return new QList<QVirtualKeyboardSelectionListModel::Type>(
      self->QVirtualKeyboardAbstractInputMethod::selectionLists());
}

//  QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>
//      QVirtualKeyboardAbstractInputMethod::patternRecognitionModes() const
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> *ritual_own_ZNK35QVirtualKeyboardAbstractInputMethod23patternRecognitionModesEv(
    const QVirtualKeyboardAbstractInputMethod *self) {
  return new QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>(
      self->QVirtualKeyboardAbstractInputMethod::patternRecognitionModes());
}

//  QVirtualKeyboardTrace
//      *QVirtualKeyboardAbstractInputMethod::traceBegin(int traceId,
//      QVirtualKeyboardInputEngine::PatternRecognitionMode
//      patternRecognitionMode, const QVariantMap &traceCaptureDeviceInfo,
//      const QVariantMap &traceScreenInfo)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardTrace *ritual_own_ZN35QVirtualKeyboardAbstractInputMethod10traceBeginEiN27QVirtualKeyboardInputEngine22PatternRecognitionModeERK4QMapI7QString8QVariantES7_(
    QVirtualKeyboardAbstractInputMethod *self,
    int traceId,
    QVirtualKeyboardInputEngine::PatternRecognitionMode patternRecognitionMode,
    const QMap<QString, QVariant> *traceCaptureDeviceInfo,
    const QMap<QString, QVariant> *traceScreenInfo) {
  return self->QVirtualKeyboardAbstractInputMethod::traceBegin(
      traceId,
      patternRecognitionMode,
      *traceCaptureDeviceInfo,
      *traceScreenInfo);
}
