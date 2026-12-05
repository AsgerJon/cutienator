//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitreader_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: the ritual of
//  typeAsControlType() was taken out, for Qt's library does not offer
//  it (it is declared and defined only in a debug build of Qt). Edited
//  by hand on 2026-11-30: the ritual is written again, doing what Qt's
//  one-line body does on the object, with its row.
//  Kept as it is when the generator runs again.
#include <QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitglobal_p.h>
#include <QtLabsStyleKit/QtLabsStyleKit>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsStyleKit/6.12.0/QtLabsStyleKit/private/qqstylekitreader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qpalette.h>
#include <QtGui/qfont.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQStyleKitReader may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQStyleKitReader : QQStyleKitReader {
  using QQStyleKitReader::classBegin;
  using QQStyleKitReader::componentComplete;
};

//  A QQStyleKitReader that Python can take functions over in. Every QQStyleKitReader
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQStyleKitReaderCall0)(const void *, int *);
typedef void (*CuteQQStyleKitReaderCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQStyleKitReaderCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQStyleKitReaderCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQStyleKitReaderCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQStyleKitReaderCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQStyleKitReaderCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQStyleKitReaderCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQStyleKitReaderCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQStyleKitReader : public QQStyleKitReader {
public:
  using QQStyleKitReader::QQStyleKitReader;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQStyleKitReader::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQStyleKitReaderCall0 call = reinterpret_cast<CuteQQStyleKitReaderCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQStyleKitReader::classBegin();
  }

  //  void QQStyleKitReader::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQStyleKitReaderCall1 call = reinterpret_cast<CuteQQStyleKitReaderCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQStyleKitReader::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQStyleKitReaderCall2 call = reinterpret_cast<CuteQQStyleKitReaderCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQStyleKitReaderCall3 call = reinterpret_cast<CuteQQStyleKitReaderCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQStyleKitReaderCall4 call = reinterpret_cast<CuteQQStyleKitReaderCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQStyleKitReaderCall5 call = reinterpret_cast<CuteQQStyleKitReaderCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQStyleKitReaderCall6 call = reinterpret_cast<CuteQQStyleKitReaderCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQStyleKitReaderCall7 call = reinterpret_cast<CuteQQStyleKitReaderCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQStyleKitReaderCall8 call = reinterpret_cast<CuteQQStyleKitReaderCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QQStyleKitReader::metaObject();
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
    return QQStyleKitReader::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQStyleKitReader::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQStyleKitReader10metaObjectEv(
    const QQStyleKitReader *self) {
  return self->metaObject();
}

//  void *QQStyleKitReader::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQStyleKitReader11qt_metacastEPKc(
    QQStyleKitReader *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString QQStyleKitReader::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QQStyleKitReader2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQStyleKitReader::tr(s, c, n));
}

//  QQStyleKitReader::QQStyleKitReader(QObject *parent)
extern "C" Q_DECL_EXPORT
QQStyleKitReader *ritual_ZN16QQStyleKitReaderC1EP7QObject(QObject *parent) {
  return new CuteQQStyleKitReader(parent);
}

//  QQStyleKitReader::~QQStyleKitReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReaderD1Ev(QQStyleKitReader *self) {
  delete self;
}

//  QQStyleKitExtendableControlType QQStyleKitReader::controlType() const
extern "C" Q_DECL_EXPORT
QQStyleKitExtendableControlType ritual_ZNK16QQStyleKitReader11controlTypeEv(
    const QQStyleKitReader *self) {
  return self->controlType();
}

//  ControlType QQStyleKitReader::typeAsControlType() const
//  Qt declares and defines it only in a debug build (QT_DEBUG), so a
//  release build of Qt has no such member; the ritual does what its body,
//  from qtdeclarative/src/labs/stylekit/qqstylekitreader.cpp, line 647,
//  does: 'return ControlType(m_type);'.
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQStyleKitReader17typeAsControlTypeEv(
    const QQStyleKitReader *self) {
  return int(QQStyleKitReader::ControlType(self->m_type));
}

//  void QQStyleKitReader::setControlType(QQStyleKitExtendableControlType
//      type)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader14setControlTypeEj(
    QQStyleKitReader *self,
    QQStyleKitExtendableControlType type) {
  self->setControlType(type);
}

//  bool QQStyleKitReader::hovered() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader7hoveredEv(const QQStyleKitReader *self) {
  return self->hovered();
}

//  void QQStyleKitReader::setHovered(bool hovered)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader10setHoveredEb(
    QQStyleKitReader *self,
    bool hovered) {
  self->setHovered(hovered);
}

//  bool QQStyleKitReader::enabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader7enabledEv(const QQStyleKitReader *self) {
  return self->enabled();
}

//  void QQStyleKitReader::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader10setEnabledEb(
    QQStyleKitReader *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  bool QQStyleKitReader::focused() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader7focusedEv(const QQStyleKitReader *self) {
  return self->focused();
}

//  void QQStyleKitReader::setFocused(bool focused)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader10setFocusedEb(
    QQStyleKitReader *self,
    bool focused) {
  self->setFocused(focused);
}

//  bool QQStyleKitReader::checked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader7checkedEv(const QQStyleKitReader *self) {
  return self->checked();
}

//  void QQStyleKitReader::setChecked(bool checked)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader10setCheckedEb(
    QQStyleKitReader *self,
    bool checked) {
  self->setChecked(checked);
}

//  bool QQStyleKitReader::pressed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader7pressedEv(const QQStyleKitReader *self) {
  return self->pressed();
}

//  void QQStyleKitReader::setPressed(bool pressed)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader10setPressedEb(
    QQStyleKitReader *self,
    bool pressed) {
  self->setPressed(pressed);
}

//  QQuickPalette *QQStyleKitReader::palette() const
extern "C" Q_DECL_EXPORT
QQuickPalette *ritual_ZNK16QQStyleKitReader7paletteEv(
    const QQStyleKitReader *self) {
  return self->palette();
}

//  void QQStyleKitReader::setPalette(QQuickPalette *palette)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader10setPaletteEP13QQuickPalette(
    QQStyleKitReader *self,
    QQuickPalette *palette) {
  self->setPalette(palette);
}

//  QPalette QQStyleKitReader::effectivePalette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZNK16QQStyleKitReader16effectivePaletteEv(
    const QQStyleKitReader *self) {
  return new QPalette(self->effectivePalette());
}

//  bool QQStyleKitReader::vertical() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader8verticalEv(const QQStyleKitReader *self) {
  return self->vertical();
}

//  void QQStyleKitReader::setVertical(bool vertical)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader11setVerticalEb(
    QQStyleKitReader *self,
    bool vertical) {
  self->setVertical(vertical);
}

//  bool QQStyleKitReader::highlighted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader11highlightedEv(
    const QQStyleKitReader *self) {
  return self->highlighted();
}

//  void QQStyleKitReader::setHighlighted(bool highlighted)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader14setHighlightedEb(
    QQStyleKitReader *self,
    bool highlighted) {
  self->setHighlighted(highlighted);
}

//  QQStyleKitStyle *QQStyleKitReader::explicitStyle() const
extern "C" Q_DECL_EXPORT
QQStyleKitStyle *ritual_ZNK16QQStyleKitReader13explicitStyleEv(
    const QQStyleKitReader *self) {
  return self->explicitStyle();
}

//  void QQStyleKitReader::setExplicitStyle(QQStyleKitStyle *style)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader16setExplicitStyleEP15QQStyleKitStyle(
    QQStyleKitReader *self,
    QQStyleKitStyle *style) {
  self->setExplicitStyle(style);
}

//  QFont QQStyleKitReader::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK16QQStyleKitReader4fontEv(const QQStyleKitReader *self) {
  return new QFont(self->font());
}

//  QQStyleKitControlProperties *QQStyleKitReader::global() const
extern "C" Q_DECL_EXPORT
QQStyleKitControlProperties *ritual_ZNK16QQStyleKitReader6globalEv(
    const QQStyleKitReader *self) {
  return self->global();
}

//  QVariant QQStyleKitReader::readStyleProperty(PropertyStorageId key) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQStyleKitReader17readStylePropertyEj(
    const QQStyleKitReader *self,
    PropertyStorageId key) {
  return new QVariant(self->readStyleProperty(key));
}

//  void QQStyleKitReader::writeStyleProperty(PropertyStorageId key, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader18writeStylePropertyEjRK8QVariant(
    QQStyleKitReader *self,
    PropertyStorageId key,
    const QVariant *value) {
  self->writeStyleProperty(key, *value);
}

//  void QQStyleKitReader::clearLocalStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader17clearLocalStorageEv(
    QQStyleKitReader *self) {
  self->clearLocalStorage();
}

//  QQSK::State QQStyleKitReader::controlState() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQStyleKitReader12controlStateEv(
    const QQStyleKitReader *self) {
  return static_cast<int>(self->controlState().toInt());
}

//  void
//      QQStyleKitReader::setControlTypeAndState(QQStyleKitExtendableControlT
//      ype controlType, QQSK::State flags, bool applyStateChange)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader22setControlTypeAndStateEj6QFlagsIN4QQSK9StateFlagEEb(
    QQStyleKitReader *self,
    QQStyleKitExtendableControlType controlType,
    int flags,
    bool applyStateChange) {
  self->setControlTypeAndState(
      controlType,
      QFlags<QQSK::StateFlag>::fromInt(flags),
      applyStateChange);
}

//  QObject *QQStyleKitReader::target() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK16QQStyleKitReader6targetEv(
    const QQStyleKitReader *self) {
  return self->target();
}

//  void QQStyleKitReader::setTarget(QObject *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader9setTargetEP7QObject(
    QQStyleKitReader *self,
    QObject *target) {
  self->setTarget(target);
}

//  void QQStyleKitReader::setCompleted(bool completed)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader12setCompletedEb(
    QQStyleKitReader *self,
    bool completed) {
  self->setCompleted(completed);
}

//  bool QQStyleKitReader::transitionsEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader18transitionsEnabledEv(
    const QQStyleKitReader *self) {
  return self->transitionsEnabled();
}

//  void QQStyleKitReader::setTransitionsEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader21setTransitionsEnabledEb(
    QQStyleKitReader *self,
    bool enabled) {
  self->setTransitionsEnabled(enabled);
}

//  void QQStyleKitReader::resetReadersForStyle(const QQStyleKitStyle *style)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader20resetReadersForStyleEPK15QQStyleKitStyle(
    const QQStyleKitStyle *style) {
  QQStyleKitReader::resetReadersForStyle(style);
}

//  void QQStyleKitReader::onPaletteChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader16onPaletteChangedEv(
    QQStyleKitReader *self) {
  self->onPaletteChanged();
}

//  void QQStyleKitReader::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader10classBeginEv(QQStyleKitReader *self) {
  self->classBegin();
}

//  void QQStyleKitReader::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader17componentCompleteEv(
    QQStyleKitReader *self) {
  self->componentComplete();
}

//  void QQStyleKitReader::updateControl(bool applyStateChange)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader13updateControlEb(
    QQStyleKitReader *self,
    bool applyStateChange) {
  self->updateControl(applyStateChange);
}

//  void QQStyleKitReader::populateLocalStorage()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader20populateLocalStorageEv(
    QQStyleKitReader *self) {
  self->populateLocalStorage();
}

//  bool QQStyleKitReader::dontEmitChangedSignals() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQStyleKitReader22dontEmitChangedSignalsEv(
    const QQStyleKitReader *self) {
  return self->dontEmitChangedSignals();
}

//  QQuickStateGroup *QQStyleKitReader::stateGroup()
extern "C" Q_DECL_EXPORT
QQuickStateGroup *ritual_ZN16QQStyleKitReader10stateGroupEv(
    QQStyleKitReader *self) {
  return self->stateGroup();
}

//  QQmlComponent *QQStyleKitReader::createControlChangesComponent() const
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_ZNK16QQStyleKitReader29createControlChangesComponentEv(
    const QQStyleKitReader *self) {
  return self->createControlChangesComponent();
}

//  QQmlComponent *QQStyleKitReader::createDelegateChangesComponent(const
//      QString &delegateName) const
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_ZNK16QQStyleKitReader30createDelegateChangesComponentERK7QString(
    const QQStyleKitReader *self,
    const QString *delegateName) {
  return self->createDelegateChangesComponent(*delegateName);
}

//  void QQStyleKitReader::instantiatePropertyChanges(QQmlComponent *comp)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader26instantiatePropertyChangesEP13QQmlComponent(
    QQStyleKitReader *self,
    QQmlComponent *comp) {
  self->instantiatePropertyChanges(comp);
}

//  void QQStyleKitReader::maybeTrackDelegates()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader19maybeTrackDelegatesEv(
    QQStyleKitReader *self) {
  self->maybeTrackDelegates();
}

//  bool QQStyleKitReader::rebuildEffectivePalette()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QQStyleKitReader23rebuildEffectivePaletteEv(
    QQStyleKitReader *self) {
  return self->rebuildEffectivePalette();
}

//  bool QQStyleKitReader::rebuildEffectiveFont()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QQStyleKitReader20rebuildEffectiveFontEv(
    QQStyleKitReader *self) {
  return self->rebuildEffectiveFont();
}

//  QQStyleKitReader as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQStyleKitReader_QQmlParserStatus(
    QQStyleKitReader *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQStyleKitReader, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQStyleKitReader(
    QQStyleKitReader *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQStyleKitReader *>(self)->take(key, call);
}

//  the method list moc wrote for QQStyleKitReader, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQStyleKitReader() {
  return &QQStyleKitReader::staticMetaObject;
}

//  void QQStyleKitReader::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QQStyleKitReader10classBeginEv(QQStyleKitReader *self) {
  static_cast<OwnQQStyleKitReader *>(self)->OwnQQStyleKitReader::classBegin();
}

//  void QQStyleKitReader::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QQStyleKitReader17componentCompleteEv(
    QQStyleKitReader *self) {
  static_cast<OwnQQStyleKitReader *>(self)->OwnQQStyleKitReader::componentComplete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQStyleKitExtendableControlType
//      QQStyleKitReader::m_type
extern "C" Q_DECL_EXPORT
QQStyleKitExtendableControlType ritual_get_16QQStyleKitReader6m_type(
    QQStyleKitReader *self) {
  return self->m_type;
}

//  writes the data member QQStyleKitExtendableControlType
//      QQStyleKitReader::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader6m_type(
    QQStyleKitReader *self,
    QQStyleKitExtendableControlType value) {
  self->m_type = value;
}

//  reads the data member bool QQStyleKitReader::m_dontEmitChangedSignals
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQStyleKitReader24m_dontEmitChangedSignals(
    QQStyleKitReader *self) {
  return self->m_dontEmitChangedSignals;
}

//  writes the data member bool QQStyleKitReader::m_dontEmitChangedSignals
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader24m_dontEmitChangedSignals(
    QQStyleKitReader *self,
    bool value) {
  self->m_dontEmitChangedSignals = value;
}

//  reads the data member bool QQStyleKitReader::m_effectiveVariationsDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQStyleKitReader26m_effectiveVariationsDirty(
    QQStyleKitReader *self) {
  return self->m_effectiveVariationsDirty;
}

//  writes the data member bool QQStyleKitReader::m_effectiveVariationsDirty
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader26m_effectiveVariationsDirty(
    QQStyleKitReader *self,
    bool value) {
  self->m_effectiveVariationsDirty = value;
}

//  reads the data member bool QQStyleKitReader::m_transitionsEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQStyleKitReader20m_transitionsEnabled(
    QQStyleKitReader *self) {
  return self->m_transitionsEnabled;
}

//  writes the data member bool QQStyleKitReader::m_transitionsEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader20m_transitionsEnabled(
    QQStyleKitReader *self,
    bool value) {
  self->m_transitionsEnabled = value;
}

//  reads the data member bool QQStyleKitReader::m_completed
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQStyleKitReader11m_completed(QQStyleKitReader *self) {
  return self->m_completed;
}

//  writes the data member bool QQStyleKitReader::m_completed
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader11m_completed(
    QQStyleKitReader *self,
    bool value) {
  self->m_completed = value;
}

//  reads the data member QPalette QQStyleKitReader::m_effectivePalette
extern "C" Q_DECL_EXPORT
QPalette *ritual_get_16QQStyleKitReader18m_effectivePalette(
    QQStyleKitReader *self) {
  return &self->m_effectivePalette;
}

//  writes the data member QPalette QQStyleKitReader::m_effectivePalette
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader18m_effectivePalette(
    QQStyleKitReader *self,
    const QPalette *value) {
  self->m_effectivePalette = *value;
}

//  reads the data member QFont QQStyleKitReader::m_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_16QQStyleKitReader6m_font(QQStyleKitReader *self) {
  return &self->m_font;
}

//  writes the data member QFont QQStyleKitReader::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader6m_font(
    QQStyleKitReader *self,
    const QFont *value) {
  self->m_font = *value;
}

//  reads the data member bool QQStyleKitReader::m_fontDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQStyleKitReader11m_fontDirty(QQStyleKitReader *self) {
  return self->m_fontDirty;
}

//  writes the data member bool QQStyleKitReader::m_fontDirty
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader11m_fontDirty(
    QQStyleKitReader *self,
    bool value) {
  self->m_fontDirty = value;
}

//  reads the data member quint64
//      QQStyleKitReader::m_lastTextFontOverridesSignature
extern "C" Q_DECL_EXPORT
quint64 ritual_get_16QQStyleKitReader32m_lastTextFontOverridesSignature(
    QQStyleKitReader *self) {
  return self->m_lastTextFontOverridesSignature;
}

//  writes the data member quint64
//      QQStyleKitReader::m_lastTextFontOverridesSignature
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader32m_lastTextFontOverridesSignature(
    QQStyleKitReader *self,
    quint64 value) {
  self->m_lastTextFontOverridesSignature = value;
}

//  reads the data member AlternateState QQStyleKitReader::m_alternateState
extern "C" Q_DECL_EXPORT
QQStyleKitReader::AlternateState ritual_get_16QQStyleKitReader16m_alternateState(
    QQStyleKitReader *self) {
  return self->m_alternateState;
}

//  writes the data member AlternateState QQStyleKitReader::m_alternateState
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader16m_alternateState(
    QQStyleKitReader *self,
    QQStyleKitReader::AlternateState value) {
  self->m_alternateState = value;
}

//  reads the data member QQSK::State QQStyleKitReader::m_state
extern "C" Q_DECL_EXPORT
int ritual_get_16QQStyleKitReader7m_state(QQStyleKitReader *self) {
  return static_cast<int>(self->m_state.toInt());
}

//  writes the data member QQSK::State QQStyleKitReader::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader7m_state(
    QQStyleKitReader *self,
    int value) {
  self->m_state = QFlags<QQSK::StateFlag>::fromInt(value);
}

//  reads the data member QQuickStateGroup * QQStyleKitReader::m_stateGroup
extern "C" Q_DECL_EXPORT
QQuickStateGroup *ritual_get_16QQStyleKitReader12m_stateGroup(
    QQStyleKitReader *self) {
  return self->m_stateGroup;
}

//  writes the data member QQuickStateGroup * QQStyleKitReader::m_stateGroup
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader12m_stateGroup(
    QQStyleKitReader *self,
    QQuickStateGroup *value) {
  self->m_stateGroup = value;
}

//  reads the data member QQSK::Delegates
//      QQStyleKitReader::m_trackedDelegates
extern "C" Q_DECL_EXPORT
int ritual_get_16QQStyleKitReader18m_trackedDelegates(
    QQStyleKitReader *self) {
  return static_cast<int>(self->m_trackedDelegates.toInt());
}

//  writes the data member QQSK::Delegates
//      QQStyleKitReader::m_trackedDelegates
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader18m_trackedDelegates(
    QQStyleKitReader *self,
    int value) {
  self->m_trackedDelegates = QFlags<QQSK::Delegate>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

//  void QQStyleKitReader::controlTypeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader18controlTypeChangedEv(
    QQStyleKitReader *self) {
  self->controlTypeChanged();
}

//  void QQStyleKitReader::customTypeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader17customTypeChangedEv(
    QQStyleKitReader *self) {
  self->customTypeChanged();
}

//  void QQStyleKitReader::propertiesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader17propertiesChangedEv(
    QQStyleKitReader *self) {
  self->propertiesChanged();
}

//  void QQStyleKitReader::enabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader14enabledChangedEv(QQStyleKitReader *self) {
  self->enabledChanged();
}

//  void QQStyleKitReader::focusedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader14focusedChangedEv(QQStyleKitReader *self) {
  self->focusedChanged();
}

//  void QQStyleKitReader::checkedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader14checkedChangedEv(QQStyleKitReader *self) {
  self->checkedChanged();
}

//  void QQStyleKitReader::hoveredChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader14hoveredChangedEv(QQStyleKitReader *self) {
  self->hoveredChanged();
}

//  void QQStyleKitReader::pressedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader14pressedChangedEv(QQStyleKitReader *self) {
  self->pressedChanged();
}

//  void QQStyleKitReader::paletteChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader14paletteChangedEv(QQStyleKitReader *self) {
  self->paletteChanged();
}

//  void QQStyleKitReader::verticalChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader15verticalChangedEv(QQStyleKitReader *self) {
  self->verticalChanged();
}

//  void QQStyleKitReader::highlightedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader18highlightedChangedEv(
    QQStyleKitReader *self) {
  self->highlightedChanged();
}

//  void QQStyleKitReader::fontChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQStyleKitReader11fontChangedEv(QQStyleKitReader *self) {
  self->fontChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  int QQStyleKitReader::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQStyleKitReader11qt_metacallEN11QMetaObject4CallEiPPv(
    QQStyleKitReader *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  reads the data member QQStyleKitPropertyStorage
//      QQStyleKitReader::m_storage
extern "C" Q_DECL_EXPORT
QHash<unsigned int, QVariant> *ritual_get_16QQStyleKitReader9m_storage(
    QQStyleKitReader *self) {
  return &self->m_storage;
}

//  writes the data member QQStyleKitPropertyStorage
//      QQStyleKitReader::m_storage
extern "C" Q_DECL_EXPORT
void ritual_set_16QQStyleKitReader9m_storage(
    QQStyleKitReader *self,
    const QHash<unsigned int, QVariant> *value) {
  self->m_storage = *value;
}
