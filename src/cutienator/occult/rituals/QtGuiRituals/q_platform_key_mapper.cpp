//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformkeymapper.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformkeymapper.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qnamespace.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QPlatformKeyMapper that Python can take functions over in. Every QPlatformKeyMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QKeyCombination> * (*CuteQPlatformKeyMapperCall0)(const void *, const QKeyEvent *, int *);
typedef int (*CuteQPlatformKeyMapperCall1)(const void *, int *);
class CuteQPlatformKeyMapper : public QPlatformKeyMapper {
public:
  using QPlatformKeyMapper::QPlatformKeyMapper;
  CuteQPlatformKeyMapper(const QPlatformKeyMapper & other) : QPlatformKeyMapper(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK18QPlatformKeyMapper23possibleKeyCombinationsEPK9QKeyEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18QPlatformKeyMapper22queryKeyboardModifiersEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QList<QKeyCombination>
  //      QPlatformKeyMapper::possibleKeyCombinations(const QKeyEvent
  //      *event) const
  QList<QKeyCombination> possibleKeyCombinations(
      const QKeyEvent *event) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformKeyMapperCall0 cuteCall = reinterpret_cast<CuteQPlatformKeyMapperCall0>(taken[0]);
      const QList<QKeyCombination> * cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformKeyMapper::possibleKeyCombinations(event);
  }

  //  Qt::KeyboardModifiers QPlatformKeyMapper::queryKeyboardModifiers()
  //      const
  Qt::KeyboardModifiers queryKeyboardModifiers() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlatformKeyMapperCall1 cuteCall = reinterpret_cast<CuteQPlatformKeyMapperCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::KeyboardModifier>::fromInt(cuteGiven);
    }
    return QPlatformKeyMapper::queryKeyboardModifiers();
  }
};

//  QPlatformKeyMapper::~QPlatformKeyMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPlatformKeyMapperD1Ev(QPlatformKeyMapper *self) {
  delete self;
}

//  QList<QKeyCombination> QPlatformKeyMapper::possibleKeyCombinations(const
//      QKeyEvent *event) const
extern "C" Q_DECL_EXPORT
QList<QKeyCombination> *ritual_ZNK18QPlatformKeyMapper23possibleKeyCombinationsEPK9QKeyEvent(
    const QPlatformKeyMapper *self,
    const QKeyEvent *event) {
  return new QList<QKeyCombination>(self->possibleKeyCombinations(event));
}

//  Qt::KeyboardModifiers QPlatformKeyMapper::queryKeyboardModifiers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QPlatformKeyMapper22queryKeyboardModifiersEv(
    const QPlatformKeyMapper *self) {
  return static_cast<int>(self->queryKeyboardModifiers().toInt());
}

//  a Python function taken by a CuteQPlatformKeyMapper, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformKeyMapper(
    QPlatformKeyMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformKeyMapper *>(self)->take(key, call);
}

//  Qt::KeyboardModifiers QPlatformKeyMapper::queryKeyboardModifiers() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QPlatformKeyMapper22queryKeyboardModifiersEv(
    const QPlatformKeyMapper *self) {
  return static_cast<int>(
      self->QPlatformKeyMapper::queryKeyboardModifiers().toInt());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlatformKeyMapper::QPlatformKeyMapper()
extern "C" Q_DECL_EXPORT
QPlatformKeyMapper *ritual_ZN18QPlatformKeyMapperC1Ev() {
  return new CuteQPlatformKeyMapper();
}

//  QPlatformKeyMapper::QPlatformKeyMapper(const QPlatformKeyMapper &other)
extern "C" Q_DECL_EXPORT
QPlatformKeyMapper *ritual_ZN18QPlatformKeyMapperC1ERKS_(
    const QPlatformKeyMapper *other) {
  return new CuteQPlatformKeyMapper(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QKeyCombination> QPlatformKeyMapper::possibleKeyCombinations(const
//      QKeyEvent *event) const
extern "C" Q_DECL_EXPORT
QList<QKeyCombination> *ritual_own_ZNK18QPlatformKeyMapper23possibleKeyCombinationsEPK9QKeyEvent(
    const QPlatformKeyMapper *self,
    const QKeyEvent *event) {
  return new QList<QKeyCombination>(
      self->QPlatformKeyMapper::possibleKeyCombinations(
          event));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformKeyMapper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformKeyMapper() {
  return new QMetaType(QMetaType::fromType<QPlatformKeyMapper>());
}
