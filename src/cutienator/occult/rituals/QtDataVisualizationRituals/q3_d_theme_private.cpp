//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dtheme_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/q3dtheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Q3DThemePrivate that Python can take functions over in. Every Q3DThemePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DThemePrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DThemePrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DThemePrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DThemePrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DThemePrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DThemePrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DThemePrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQ3DThemePrivate : public Q3DThemePrivate {
public:
  using Q3DThemePrivate::Q3DThemePrivate;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQ3DThemePrivateCall0 call = reinterpret_cast<CuteQ3DThemePrivateCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQ3DThemePrivateCall1 call = reinterpret_cast<CuteQ3DThemePrivateCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQ3DThemePrivateCall2 call = reinterpret_cast<CuteQ3DThemePrivateCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQ3DThemePrivateCall3 call = reinterpret_cast<CuteQ3DThemePrivateCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQ3DThemePrivateCall4 call = reinterpret_cast<CuteQ3DThemePrivateCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQ3DThemePrivateCall5 call = reinterpret_cast<CuteQ3DThemePrivateCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQ3DThemePrivateCall6 call = reinterpret_cast<CuteQ3DThemePrivateCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Q3DThemePrivate::metaObject();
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
    return Q3DThemePrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Q3DThemePrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15Q3DThemePrivate10metaObjectEv(
    const Q3DThemePrivate *self) {
  return self->metaObject();
}

//  void *Q3DThemePrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15Q3DThemePrivate11qt_metacastEPKc(
    Q3DThemePrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Q3DThemePrivate::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15Q3DThemePrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    Q3DThemePrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Q3DThemePrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15Q3DThemePrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Q3DThemePrivate::tr(s, c, n));
}

//  Q3DThemePrivate::Q3DThemePrivate(Q3DTheme *q)
extern "C" Q_DECL_EXPORT
Q3DThemePrivate *ritual_ZN15Q3DThemePrivateC1EP8Q3DTheme(Q3DTheme *q) {
  return new CuteQ3DThemePrivate(q);
}

//  Q3DThemePrivate::~Q3DThemePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DThemePrivateD1Ev(Q3DThemePrivate *self) {
  delete self;
}

//  void Q3DThemePrivate::resetDirtyBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DThemePrivate14resetDirtyBitsEv(Q3DThemePrivate *self) {
  self->resetDirtyBits();
}

//  bool Q3DThemePrivate::sync(Q3DThemePrivate &other)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15Q3DThemePrivate4syncERS_(
    Q3DThemePrivate *self,
    Q3DThemePrivate *other) {
  return self->sync(*other);
}

//  bool Q3DThemePrivate::isDefaultTheme()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15Q3DThemePrivate14isDefaultThemeEv(Q3DThemePrivate *self) {
  return self->isDefaultTheme();
}

//  void Q3DThemePrivate::setDefaultTheme(bool isDefault)
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DThemePrivate15setDefaultThemeEb(
    Q3DThemePrivate *self,
    bool isDefault) {
  self->setDefaultTheme(isDefault);
}

//  bool Q3DThemePrivate::isForcePredefinedType()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15Q3DThemePrivate21isForcePredefinedTypeEv(
    Q3DThemePrivate *self) {
  return self->isForcePredefinedType();
}

//  void Q3DThemePrivate::setForcePredefinedType(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DThemePrivate22setForcePredefinedTypeEb(
    Q3DThemePrivate *self,
    bool enable) {
  self->setForcePredefinedType(enable);
}

//  void Q3DThemePrivate::needRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN15Q3DThemePrivate10needRenderEv(Q3DThemePrivate *self) {
  self->needRender();
}

//  a Python function taken by a CuteQ3DThemePrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Q3DThemePrivate(
    Q3DThemePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQ3DThemePrivate *>(self)->take(key, call);
}

//  the method list moc wrote for Q3DThemePrivate, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Q3DThemePrivate() {
  return &Q3DThemePrivate::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtGui/qfont.h>
#include <QtCore/qlist.h>

//  reads the data member Q3DTheme::Theme Q3DThemePrivate::m_themeId
extern "C" Q_DECL_EXPORT
Q3DTheme::Theme ritual_get_15Q3DThemePrivate9m_themeId(
    Q3DThemePrivate *self) {
  return self->m_themeId;
}

//  writes the data member Q3DTheme::Theme Q3DThemePrivate::m_themeId
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate9m_themeId(
    Q3DThemePrivate *self,
    Q3DTheme::Theme value) {
  self->m_themeId = value;
}

//  reads the data member Q3DThemeDirtyBitField Q3DThemePrivate::m_dirtyBits
extern "C" Q_DECL_EXPORT
Q3DThemeDirtyBitField *ritual_get_15Q3DThemePrivate11m_dirtyBits(
    Q3DThemePrivate *self) {
  return &self->m_dirtyBits;
}

//  writes the data member Q3DThemeDirtyBitField Q3DThemePrivate::m_dirtyBits
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate11m_dirtyBits(
    Q3DThemePrivate *self,
    const Q3DThemeDirtyBitField *value) {
  self->m_dirtyBits = *value;
}

//  reads the data member QList<QColor> Q3DThemePrivate::m_baseColors
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_get_15Q3DThemePrivate12m_baseColors(
    Q3DThemePrivate *self) {
  return &self->m_baseColors;
}

//  writes the data member QList<QColor> Q3DThemePrivate::m_baseColors
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate12m_baseColors(
    Q3DThemePrivate *self,
    const QList<QColor> *value) {
  self->m_baseColors = *value;
}

//  reads the data member QColor Q3DThemePrivate::m_backgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15Q3DThemePrivate17m_backgroundColor(
    Q3DThemePrivate *self) {
  return &self->m_backgroundColor;
}

//  writes the data member QColor Q3DThemePrivate::m_backgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate17m_backgroundColor(
    Q3DThemePrivate *self,
    const QColor *value) {
  self->m_backgroundColor = *value;
}

//  reads the data member QColor Q3DThemePrivate::m_windowColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15Q3DThemePrivate13m_windowColor(Q3DThemePrivate *self) {
  return &self->m_windowColor;
}

//  writes the data member QColor Q3DThemePrivate::m_windowColor
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate13m_windowColor(
    Q3DThemePrivate *self,
    const QColor *value) {
  self->m_windowColor = *value;
}

//  reads the data member QColor Q3DThemePrivate::m_textColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15Q3DThemePrivate11m_textColor(Q3DThemePrivate *self) {
  return &self->m_textColor;
}

//  writes the data member QColor Q3DThemePrivate::m_textColor
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate11m_textColor(
    Q3DThemePrivate *self,
    const QColor *value) {
  self->m_textColor = *value;
}

//  reads the data member QColor Q3DThemePrivate::m_textBackgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15Q3DThemePrivate21m_textBackgroundColor(
    Q3DThemePrivate *self) {
  return &self->m_textBackgroundColor;
}

//  writes the data member QColor Q3DThemePrivate::m_textBackgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate21m_textBackgroundColor(
    Q3DThemePrivate *self,
    const QColor *value) {
  self->m_textBackgroundColor = *value;
}

//  reads the data member QColor Q3DThemePrivate::m_gridLineColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15Q3DThemePrivate15m_gridLineColor(
    Q3DThemePrivate *self) {
  return &self->m_gridLineColor;
}

//  writes the data member QColor Q3DThemePrivate::m_gridLineColor
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate15m_gridLineColor(
    Q3DThemePrivate *self,
    const QColor *value) {
  self->m_gridLineColor = *value;
}

//  reads the data member QColor Q3DThemePrivate::m_singleHighlightColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15Q3DThemePrivate22m_singleHighlightColor(
    Q3DThemePrivate *self) {
  return &self->m_singleHighlightColor;
}

//  writes the data member QColor Q3DThemePrivate::m_singleHighlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate22m_singleHighlightColor(
    Q3DThemePrivate *self,
    const QColor *value) {
  self->m_singleHighlightColor = *value;
}

//  reads the data member QColor Q3DThemePrivate::m_multiHighlightColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15Q3DThemePrivate21m_multiHighlightColor(
    Q3DThemePrivate *self) {
  return &self->m_multiHighlightColor;
}

//  writes the data member QColor Q3DThemePrivate::m_multiHighlightColor
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate21m_multiHighlightColor(
    Q3DThemePrivate *self,
    const QColor *value) {
  self->m_multiHighlightColor = *value;
}

//  reads the data member QColor Q3DThemePrivate::m_lightColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_15Q3DThemePrivate12m_lightColor(Q3DThemePrivate *self) {
  return &self->m_lightColor;
}

//  writes the data member QColor Q3DThemePrivate::m_lightColor
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate12m_lightColor(
    Q3DThemePrivate *self,
    const QColor *value) {
  self->m_lightColor = *value;
}

//  reads the data member QList<QLinearGradient>
//      Q3DThemePrivate::m_baseGradients
extern "C" Q_DECL_EXPORT
QList<QLinearGradient> *ritual_get_15Q3DThemePrivate15m_baseGradients(
    Q3DThemePrivate *self) {
  return &self->m_baseGradients;
}

//  writes the data member QList<QLinearGradient>
//      Q3DThemePrivate::m_baseGradients
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate15m_baseGradients(
    Q3DThemePrivate *self,
    const QList<QLinearGradient> *value) {
  self->m_baseGradients = *value;
}

//  reads the data member QLinearGradient
//      Q3DThemePrivate::m_singleHighlightGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_15Q3DThemePrivate25m_singleHighlightGradient(
    Q3DThemePrivate *self) {
  return &self->m_singleHighlightGradient;
}

//  writes the data member QLinearGradient
//      Q3DThemePrivate::m_singleHighlightGradient
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate25m_singleHighlightGradient(
    Q3DThemePrivate *self,
    const QLinearGradient *value) {
  self->m_singleHighlightGradient = *value;
}

//  reads the data member QLinearGradient
//      Q3DThemePrivate::m_multiHighlightGradient
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_get_15Q3DThemePrivate24m_multiHighlightGradient(
    Q3DThemePrivate *self) {
  return &self->m_multiHighlightGradient;
}

//  writes the data member QLinearGradient
//      Q3DThemePrivate::m_multiHighlightGradient
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate24m_multiHighlightGradient(
    Q3DThemePrivate *self,
    const QLinearGradient *value) {
  self->m_multiHighlightGradient = *value;
}

//  reads the data member float Q3DThemePrivate::m_lightStrength
extern "C" Q_DECL_EXPORT
float ritual_get_15Q3DThemePrivate15m_lightStrength(Q3DThemePrivate *self) {
  return self->m_lightStrength;
}

//  writes the data member float Q3DThemePrivate::m_lightStrength
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate15m_lightStrength(
    Q3DThemePrivate *self,
    float value) {
  self->m_lightStrength = value;
}

//  reads the data member float Q3DThemePrivate::m_ambientLightStrength
extern "C" Q_DECL_EXPORT
float ritual_get_15Q3DThemePrivate22m_ambientLightStrength(
    Q3DThemePrivate *self) {
  return self->m_ambientLightStrength;
}

//  writes the data member float Q3DThemePrivate::m_ambientLightStrength
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate22m_ambientLightStrength(
    Q3DThemePrivate *self,
    float value) {
  self->m_ambientLightStrength = value;
}

//  reads the data member float Q3DThemePrivate::m_highlightLightStrength
extern "C" Q_DECL_EXPORT
float ritual_get_15Q3DThemePrivate24m_highlightLightStrength(
    Q3DThemePrivate *self) {
  return self->m_highlightLightStrength;
}

//  writes the data member float Q3DThemePrivate::m_highlightLightStrength
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate24m_highlightLightStrength(
    Q3DThemePrivate *self,
    float value) {
  self->m_highlightLightStrength = value;
}

//  reads the data member bool Q3DThemePrivate::m_labelBorders
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DThemePrivate14m_labelBorders(Q3DThemePrivate *self) {
  return self->m_labelBorders;
}

//  writes the data member bool Q3DThemePrivate::m_labelBorders
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate14m_labelBorders(
    Q3DThemePrivate *self,
    bool value) {
  self->m_labelBorders = value;
}

//  reads the data member Q3DTheme::ColorStyle Q3DThemePrivate::m_colorStyle
extern "C" Q_DECL_EXPORT
Q3DTheme::ColorStyle ritual_get_15Q3DThemePrivate12m_colorStyle(
    Q3DThemePrivate *self) {
  return self->m_colorStyle;
}

//  writes the data member Q3DTheme::ColorStyle Q3DThemePrivate::m_colorStyle
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate12m_colorStyle(
    Q3DThemePrivate *self,
    Q3DTheme::ColorStyle value) {
  self->m_colorStyle = value;
}

//  reads the data member QFont Q3DThemePrivate::m_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_15Q3DThemePrivate6m_font(Q3DThemePrivate *self) {
  return &self->m_font;
}

//  writes the data member QFont Q3DThemePrivate::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate6m_font(
    Q3DThemePrivate *self,
    const QFont *value) {
  self->m_font = *value;
}

//  reads the data member bool Q3DThemePrivate::m_backgoundEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DThemePrivate18m_backgoundEnabled(
    Q3DThemePrivate *self) {
  return self->m_backgoundEnabled;
}

//  writes the data member bool Q3DThemePrivate::m_backgoundEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate18m_backgoundEnabled(
    Q3DThemePrivate *self,
    bool value) {
  self->m_backgoundEnabled = value;
}

//  reads the data member bool Q3DThemePrivate::m_gridEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DThemePrivate13m_gridEnabled(Q3DThemePrivate *self) {
  return self->m_gridEnabled;
}

//  writes the data member bool Q3DThemePrivate::m_gridEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate13m_gridEnabled(
    Q3DThemePrivate *self,
    bool value) {
  self->m_gridEnabled = value;
}

//  reads the data member bool Q3DThemePrivate::m_labelBackground
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DThemePrivate17m_labelBackground(Q3DThemePrivate *self) {
  return self->m_labelBackground;
}

//  writes the data member bool Q3DThemePrivate::m_labelBackground
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate17m_labelBackground(
    Q3DThemePrivate *self,
    bool value) {
  self->m_labelBackground = value;
}

//  reads the data member bool Q3DThemePrivate::m_isDefaultTheme
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DThemePrivate16m_isDefaultTheme(Q3DThemePrivate *self) {
  return self->m_isDefaultTheme;
}

//  writes the data member bool Q3DThemePrivate::m_isDefaultTheme
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate16m_isDefaultTheme(
    Q3DThemePrivate *self,
    bool value) {
  self->m_isDefaultTheme = value;
}

//  reads the data member bool Q3DThemePrivate::m_forcePredefinedType
extern "C" Q_DECL_EXPORT
bool ritual_get_15Q3DThemePrivate21m_forcePredefinedType(
    Q3DThemePrivate *self) {
  return self->m_forcePredefinedType;
}

//  writes the data member bool Q3DThemePrivate::m_forcePredefinedType
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate21m_forcePredefinedType(
    Q3DThemePrivate *self,
    bool value) {
  self->m_forcePredefinedType = value;
}

//  reads the data member Q3DTheme * Q3DThemePrivate::q_ptr
extern "C" Q_DECL_EXPORT
Q3DTheme *ritual_get_15Q3DThemePrivate5q_ptr(Q3DThemePrivate *self) {
  return self->q_ptr;
}

//  writes the data member Q3DTheme * Q3DThemePrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_15Q3DThemePrivate5q_ptr(
    Q3DThemePrivate *self,
    Q3DTheme *value) {
  self->q_ptr = value;
}
