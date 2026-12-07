//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QAccessibleActionInterface that Python can take functions over in. Every QAccessibleActionInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleActionInterfaceCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleActionInterfaceCall1)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleActionInterfaceCall2)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleActionInterfaceCall3)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleActionInterfaceCall4)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleActionInterface : public QAccessibleActionInterface {
public:
  using QAccessibleActionInterface::QAccessibleActionInterface;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleActionInterface::actionNames() const
  QStringList actionNames() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleActionInterfaceCall0 cuteCall = reinterpret_cast<CuteQAccessibleActionInterfaceCall0>(taken[0]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionName(const QString
  //      &name) const
  QString localizedActionName(const QString &name) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleActionInterfaceCall1 cuteCall = reinterpret_cast<CuteQAccessibleActionInterfaceCall1>(taken[1]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleActionInterface::localizedActionName(name);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionDescription(const
  //      QString &name) const
  QString localizedActionDescription(const QString &name) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleActionInterfaceCall2 cuteCall = reinterpret_cast<CuteQAccessibleActionInterfaceCall2>(taken[2]);
      QString * cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleActionInterface::localizedActionDescription(name);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleActionInterface::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleActionInterfaceCall3 cuteCall = reinterpret_cast<CuteQAccessibleActionInterfaceCall3>(taken[3]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleActionInterface::keyBindingsForAction(const
  //      QString &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleActionInterfaceCall4 cuteCall = reinterpret_cast<CuteQAccessibleActionInterfaceCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QString QAccessibleActionInterface::tr(const char *sourceText, const char
//      *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface2trEPKcS1_i(
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(
      QAccessibleActionInterface::tr(
          sourceText,
          disambiguation,
          n));
}

//  QAccessibleActionInterface::~QAccessibleActionInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibleActionInterfaceD1Ev(
    QAccessibleActionInterface *self) {
  delete self;
}

//  QStringList QAccessibleActionInterface::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK26QAccessibleActionInterface11actionNamesEv(
    const QAccessibleActionInterface *self) {
  return new QList<QString>(self->actionNames());
}

//  QString QAccessibleActionInterface::localizedActionName(const QString
//      &name) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString(
    const QAccessibleActionInterface *self,
    const QString *name) {
  return new QString(self->localizedActionName(*name));
}

//  QString QAccessibleActionInterface::localizedActionDescription(const
//      QString &name) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString(
    const QAccessibleActionInterface *self,
    const QString *name) {
  return new QString(self->localizedActionDescription(*name));
}

//  void QAccessibleActionInterface::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibleActionInterface8doActionERK7QString(
    QAccessibleActionInterface *self,
    const QString *actionName) {
  self->doAction(*actionName);
}

//  QStringList QAccessibleActionInterface::keyBindingsForAction(const
//      QString &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString(
    const QAccessibleActionInterface *self,
    const QString *actionName) {
  return new QList<QString>(self->keyBindingsForAction(*actionName));
}

//  const QString &QAccessibleActionInterface::pressAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface11pressActionEv() {
  return new QString(QAccessibleActionInterface::pressAction());
}

//  const QString &QAccessibleActionInterface::increaseAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface14increaseActionEv() {
  return new QString(QAccessibleActionInterface::increaseAction());
}

//  const QString &QAccessibleActionInterface::decreaseAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface14decreaseActionEv() {
  return new QString(QAccessibleActionInterface::decreaseAction());
}

//  const QString &QAccessibleActionInterface::showMenuAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface14showMenuActionEv() {
  return new QString(QAccessibleActionInterface::showMenuAction());
}

//  const QString &QAccessibleActionInterface::setFocusAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface14setFocusActionEv() {
  return new QString(QAccessibleActionInterface::setFocusAction());
}

//  const QString &QAccessibleActionInterface::showOnScreenAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface18showOnScreenActionEv() {
  return new QString(QAccessibleActionInterface::showOnScreenAction());
}

//  const QString &QAccessibleActionInterface::toggleAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface12toggleActionEv() {
  return new QString(QAccessibleActionInterface::toggleAction());
}

//  QString QAccessibleActionInterface::scrollLeftAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface16scrollLeftActionEv() {
  return new QString(QAccessibleActionInterface::scrollLeftAction());
}

//  QString QAccessibleActionInterface::scrollRightAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface17scrollRightActionEv() {
  return new QString(QAccessibleActionInterface::scrollRightAction());
}

//  QString QAccessibleActionInterface::scrollUpAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface14scrollUpActionEv() {
  return new QString(QAccessibleActionInterface::scrollUpAction());
}

//  QString QAccessibleActionInterface::scrollDownAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface16scrollDownActionEv() {
  return new QString(QAccessibleActionInterface::scrollDownAction());
}

//  QString QAccessibleActionInterface::nextPageAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface14nextPageActionEv() {
  return new QString(QAccessibleActionInterface::nextPageAction());
}

//  QString QAccessibleActionInterface::previousPageAction()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAccessibleActionInterface18previousPageActionEv() {
  return new QString(QAccessibleActionInterface::previousPageAction());
}

//  a Python function taken by a CuteQAccessibleActionInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleActionInterface(
    QAccessibleActionInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleActionInterface *>(self)->take(key, call);
}

//  QString QAccessibleActionInterface::localizedActionName(const QString
//      &name) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString(
    const QAccessibleActionInterface *self,
    const QString *name) {
  return new QString(
      self->QAccessibleActionInterface::localizedActionName(
          *name));
}

//  QString QAccessibleActionInterface::localizedActionDescription(const
//      QString &name) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString(
    const QAccessibleActionInterface *self,
    const QString *name) {
  return new QString(
      self->QAccessibleActionInterface::localizedActionDescription(
          *name));
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)

//  QAccessibleActionInterface::QAccessibleActionInterface()
extern "C" Q_DECL_EXPORT
QAccessibleActionInterface *ritual_ZN26QAccessibleActionInterfaceC1Ev() {
  return new CuteQAccessibleActionInterface();
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleActionInterface, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleActionInterface() {
  return new QMetaType(QMetaType::fromType<QAccessibleActionInterface>());
}

#endif  // QT_CONFIG(accessibility)
