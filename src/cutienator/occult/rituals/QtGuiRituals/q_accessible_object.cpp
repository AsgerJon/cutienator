//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessibleobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessibleobject.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qaccessible.h>
#include <QtGui/qcolor.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QAccessibleObject that Python can take functions over in. Every QAccessibleObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleObjectCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleObjectCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleObjectCall2)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleObjectCall3)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleObjectCall4)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleObjectCall5)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleObjectCall6)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleObjectCall7)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleObjectCall8)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleObjectCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleObjectCall10)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleObjectCall11)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleObjectCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QAccessible::State * (*CuteQAccessibleObjectCall13)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleObjectCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleObjectCall15)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleObjectCall16)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleObjectCall17)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
//  By hand on 2026-12-23 (the ledger's P223); see cute_ends.cpp.
void cuteEndOfQtGui(const void *object);
class CuteQAccessibleObject : public QAccessibleObject {
public:
  using QAccessibleObject::QAccessibleObject;
  void *taken[18] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQAccessibleObject() override { cuteEndOfQtGui(this); }

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  bool QAccessibleObject::isValid() const
  bool isValid() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall0 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleObject::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall1 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleObject::object();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleObject::rect() const
  QRect rect() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall2 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall2>(taken[2]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleObject::rect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleObject::setText(QAccessible::Text t, const QString
  //      &text)
  void setText(QAccessible::Text t, const QString &text) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall3 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall3>(taken[3]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleObject::setText(t, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall4 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleObject::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleInterface::window() const
  QWindow *window() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall5 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleInterface::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleInterface::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall6 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleInterface::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleInterface::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall7 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleInterface::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall8 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleInterface::childCount() const
  int childCount() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall9 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall9>(taken[9]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleInterface::indexOfChild(const QAccessibleInterface
  //      *a0) const
  int indexOfChild(const QAccessibleInterface *a0) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall10 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall10>(taken[10]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleInterface::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall11 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall11>(taken[11]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleInterface::role() const
  QAccessible::Role role() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall12 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall12>(taken[12]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessible::Role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::State QAccessibleInterface::state() const
  QAccessible::State state() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall13 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall13>(taken[13]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessible::State();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleInterface::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall14 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall14>(taken[14]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleInterface::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleInterface::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall15 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall15>(taken[15]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleInterface::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall16 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall16>(taken[16]);
      cuteCall(this, id, data, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleInterface::virtual_hook(id, data);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void *QAccessibleInterface::interface_cast(QAccessible::InterfaceType
  //      a0)
  void *interface_cast(QAccessible::InterfaceType a0) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleObjectCall17 cuteCall = reinterpret_cast<CuteQAccessibleObjectCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleInterface::interface_cast(a0);
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleObject::QAccessibleObject(QObject *object)
extern "C" Q_DECL_EXPORT
QAccessibleObject *ritual_ZN17QAccessibleObjectC1EP7QObject(
    QObject *object) {
  return new CuteQAccessibleObject(object);
}

//  bool QAccessibleObject::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QAccessibleObject7isValidEv(const QAccessibleObject *self) {
  return self->isValid();
}

//  QObject *QAccessibleObject::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK17QAccessibleObject6objectEv(
    const QAccessibleObject *self) {
  return self->object();
}

//  QRect QAccessibleObject::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK17QAccessibleObject4rectEv(const QAccessibleObject *self) {
  return new QRect(self->rect());
}

//  void QAccessibleObject::setText(QAccessible::Text t, const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QAccessibleObject7setTextEN11QAccessible4TextERK7QString(
    QAccessibleObject *self,
    QAccessible::Text t,
    const QString *text) {
  self->setText(t, *text);
}

//  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK17QAccessibleObject7childAtEii(
    const QAccessibleObject *self,
    int x,
    int y) {
  return self->childAt(x, y);
}

//  QAccessibleObject::~QAccessibleObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QAccessibleObjectD1Ev(QAccessibleObject *self) {
  delete self;
}

//  a Python function taken by a CuteQAccessibleObject, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleObject(
    QAccessibleObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleObject *>(self)->take(key, call);
}

//  the QMetaType of QAccessibleObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleObject() {
  return new QMetaType(QMetaType::fromType<QAccessibleObject>());
}

//  bool QAccessibleObject::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QAccessibleObject7isValidEv(
    const QAccessibleObject *self) {
  return self->QAccessibleObject::isValid();
}

//  QObject *QAccessibleObject::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK17QAccessibleObject6objectEv(
    const QAccessibleObject *self) {
  return self->QAccessibleObject::object();
}

//  QRect QAccessibleObject::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK17QAccessibleObject4rectEv(
    const QAccessibleObject *self) {
  return new QRect(self->QAccessibleObject::rect());
}

//  void QAccessibleObject::setText(QAccessible::Text t, const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QAccessibleObject7setTextEN11QAccessible4TextERK7QString(
    QAccessibleObject *self,
    QAccessible::Text t,
    const QString *text) {
  self->QAccessibleObject::setText(t, *text);
}

//  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK17QAccessibleObject7childAtEii(
    const QAccessibleObject *self,
    int x,
    int y) {
  return self->QAccessibleObject::childAt(x, y);
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
