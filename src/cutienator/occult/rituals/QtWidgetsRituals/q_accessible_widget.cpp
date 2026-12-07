//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qaccessiblewidget.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#include <QtWidgets/qaccessiblewidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#endif
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>
#include <utility>
#include <QtGui/QAccessibleInterface>
#include <QtGui/QAccessible>
#include <QtCore/QFlags>

//  A QAccessibleWidget that Python can take functions over in. Every QAccessibleWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleWidgetCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleWidgetCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleWidgetCall2)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleWidgetCall3)(const void *, const QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleWidgetCall4)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleWidgetCall5)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleWidgetCall6)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleWidgetCall7)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleWidgetCall8)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleWidgetCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QAccessible::State * (*CuteQAccessibleWidgetCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleWidgetCall11)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QColor * (*CuteQAccessibleWidgetCall12)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleWidgetCall13)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleWidgetCall14)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleWidgetCall15)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QString> * (*CuteQAccessibleWidgetCall16)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleWidgetCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleWidgetCall18)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleWidgetCall19)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleWidgetCall20)(const void *, int, void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleWidgetCall21)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleWidgetCall22)(const void *, const QString *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleWidget : public QAccessibleWidget {
public:
  using QAccessibleWidget::QAccessibleWidget;
  void *taken[23] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7isValidEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6windowEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10childCountEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface12indexOfChildEPKS_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface10focusChildEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4rectEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6parentEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5childEi")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4textEN11QAccessible4TextE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface4roleEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface5stateEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15foregroundColorEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface15backgroundColorEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface14interface_castEN11QAccessible13InterfaceTypeE")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface11actionNamesEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN26QAccessibleActionInterface8doActionERK7QString")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface20keyBindingsForActionERK7QString")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface6objectEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface7setTextEN11QAccessible4TextERK7QString")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK20QAccessibleInterface7childAtEii")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QAccessibleInterface12virtual_hookEiPv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface19localizedActionNameERK7QString")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK26QAccessibleActionInterface26localizedActionDescriptionERK7QString")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  bool QAccessibleWidget::isValid() const
  bool isValid() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall0 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::isValid();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QWindow *QAccessibleWidget::window() const
  QWindow *window() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall1 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWindow *>(cuteGiven);
    }
    return QAccessibleWidget::window();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::childCount() const
  int childCount() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall2 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::childCount();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleWidget::indexOfChild(const QAccessibleInterface
  //      *child) const
  int indexOfChild(const QAccessibleInterface *child) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall3 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall3>(taken[3]);
      int cuteGiven = cuteCall(this, child, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleWidget::indexOfChild(child);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::focusChild() const
  QAccessibleInterface *focusChild() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall4 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::focusChild();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleWidget::rect() const
  QRect rect() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall5 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall5>(taken[5]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::rect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::parent() const
  QAccessibleInterface *parent() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall6 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::parent();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleWidget::child(int index) const
  QAccessibleInterface *child(int index) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall7 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleWidget::child(index);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleWidget::text(QAccessible::Text t) const
  QString text(QAccessible::Text t) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall8 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall8>(taken[8]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleWidget::text(t);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QAccessibleWidget::role() const
  QAccessible::Role role() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall9 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall9>(taken[9]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QAccessibleWidget::role();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::State QAccessibleWidget::state() const
  QAccessible::State state() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall10 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall10>(taken[10]);
      const QAccessible::State * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::state();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::foregroundColor() const
  QColor foregroundColor() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall11 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall11>(taken[11]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::foregroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QColor QAccessibleWidget::backgroundColor() const
  QColor backgroundColor() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall12 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall12>(taken[12]);
      const QColor * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::backgroundColor();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void *QAccessibleWidget::interface_cast(QAccessible::InterfaceType t)
  void *interface_cast(QAccessible::InterfaceType t) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall13 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, static_cast<int>(t), &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QAccessibleWidget::interface_cast(t);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::actionNames() const
  QStringList actionNames() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall14 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall14>(taken[14]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::actionNames();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleWidget::doAction(const QString &actionName)
  void doAction(const QString &actionName) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall15 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall15>(taken[15]);
      cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleWidget::doAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QStringList QAccessibleWidget::keyBindingsForAction(const QString
  //      &actionName) const
  QStringList keyBindingsForAction(
      const QString &actionName) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall16 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall16>(taken[16]);
      const QList<QString> * cuteGiven = cuteCall(this, &actionName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAccessibleWidget::keyBindingsForAction(actionName);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QObject *QAccessibleObject::object() const
  QObject *object() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall17 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QAccessibleObject::object();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleObject::setText(QAccessible::Text t, const QString
  //      &text)
  void setText(QAccessible::Text t, const QString &text) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall18 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall18>(taken[18]);
      cuteCall(this, static_cast<int>(t), &text, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleObject::setText(t, text);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleObject::childAt(int x, int y) const
  QAccessibleInterface *childAt(int x, int y) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall19 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall19>(taken[19]);
      void * cuteGiven = cuteCall(this, x, y, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleObject::childAt(x, y);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleInterface::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall20 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall20>(taken[20]);
      cuteCall(this, id, data, &cuteHandled);
      if (cuteHandled) return;
    }
    QAccessibleInterface::virtual_hook(id, data);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleActionInterface::localizedActionName(const QString
  //      &name) const
  QString localizedActionName(const QString &name) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall21 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAccessibleWidgetCall22 cuteCall = reinterpret_cast<CuteQAccessibleWidgetCall22>(taken[22]);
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
};

//  QAccessibleWidget::QAccessibleWidget(QWidget *o, QAccessible::Role r)
extern "C" Q_DECL_EXPORT
QAccessibleWidget *ritual_ZN17QAccessibleWidgetC1EP7QWidgetN11QAccessible4RoleE(
    QWidget *o,
    QAccessible::Role r) {
  return new CuteQAccessibleWidget(o, r);
}

//  QAccessibleWidget::QAccessibleWidget(QWidget *o, QAccessible::Role r,
//      const QString &name)
extern "C" Q_DECL_EXPORT
QAccessibleWidget *ritual_ZN17QAccessibleWidgetC1EP7QWidgetN11QAccessible4RoleERK7QString(
    QWidget *o,
    QAccessible::Role r,
    const QString *name) {
  return new CuteQAccessibleWidget(o, r, *name);
}

//  bool QAccessibleWidget::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QAccessibleWidget7isValidEv(const QAccessibleWidget *self) {
  return self->isValid();
}

//  QWindow *QAccessibleWidget::window() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZNK17QAccessibleWidget6windowEv(
    const QAccessibleWidget *self) {
  return self->window();
}

//  int QAccessibleWidget::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QAccessibleWidget10childCountEv(
    const QAccessibleWidget *self) {
  return self->childCount();
}

//  int QAccessibleWidget::indexOfChild(const QAccessibleInterface *child)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QAccessibleWidget12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleWidget *self,
    const QAccessibleInterface *child) {
  return self->indexOfChild(child);
}

//  QList<std::pair<QAccessibleInterface *, QAccessible::Relation>>
//      QAccessibleWidget::relations(QAccessible::Relation match) const
extern "C" Q_DECL_EXPORT
QList<std::pair<QAccessibleInterface *, QAccessible::Relation>> *ritual_ZNK17QAccessibleWidget9relationsE6QFlagsIN11QAccessible12RelationFlagEE(
    const QAccessibleWidget *self,
    int match) {
  return new QList<std::pair<QAccessibleInterface *, QAccessible::Relation>>(
      self->relations(
          QFlags<QAccessible::RelationFlag>::fromInt(match)));
}

//  QAccessibleInterface *QAccessibleWidget::focusChild() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK17QAccessibleWidget10focusChildEv(
    const QAccessibleWidget *self) {
  return self->focusChild();
}

//  QRect QAccessibleWidget::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK17QAccessibleWidget4rectEv(const QAccessibleWidget *self) {
  return new QRect(self->rect());
}

//  QAccessibleInterface *QAccessibleWidget::parent() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK17QAccessibleWidget6parentEv(
    const QAccessibleWidget *self) {
  return self->parent();
}

//  QAccessibleInterface *QAccessibleWidget::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK17QAccessibleWidget5childEi(
    const QAccessibleWidget *self,
    int index) {
  return self->child(index);
}

//  QString QAccessibleWidget::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QAccessibleWidget4textEN11QAccessible4TextE(
    const QAccessibleWidget *self,
    QAccessible::Text t) {
  return new QString(self->text(t));
}

//  QAccessible::Role QAccessibleWidget::role() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_ZNK17QAccessibleWidget4roleEv(
    const QAccessibleWidget *self) {
  return self->role();
}

//  QAccessible::State QAccessibleWidget::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK17QAccessibleWidget5stateEv(
    const QAccessibleWidget *self) {
  return new QAccessible::State(self->state());
}

//  QColor QAccessibleWidget::foregroundColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK17QAccessibleWidget15foregroundColorEv(
    const QAccessibleWidget *self) {
  return new QColor(self->foregroundColor());
}

//  QColor QAccessibleWidget::backgroundColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK17QAccessibleWidget15backgroundColorEv(
    const QAccessibleWidget *self) {
  return new QColor(self->backgroundColor());
}

//  void *QAccessibleWidget::interface_cast(QAccessible::InterfaceType t)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QAccessibleWidget14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleWidget *self,
    QAccessible::InterfaceType t) {
  return self->interface_cast(t);
}

//  QStringList QAccessibleWidget::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QAccessibleWidget11actionNamesEv(
    const QAccessibleWidget *self) {
  return new QList<QString>(self->actionNames());
}

//  void QAccessibleWidget::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QAccessibleWidget8doActionERK7QString(
    QAccessibleWidget *self,
    const QString *actionName) {
  self->doAction(*actionName);
}

//  QStringList QAccessibleWidget::keyBindingsForAction(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK17QAccessibleWidget20keyBindingsForActionERK7QString(
    const QAccessibleWidget *self,
    const QString *actionName) {
  return new QList<QString>(self->keyBindingsForAction(*actionName));
}

//  QAccessibleWidget::~QAccessibleWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QAccessibleWidgetD1Ev(QAccessibleWidget *self) {
  delete self;
}

//  QWidget *QAccessibleWidget::widget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK17QAccessibleWidget6widgetEv(
    const QAccessibleWidget *self) {
  return self->widget();
}

//  QObject *QAccessibleWidget::parentObject() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK17QAccessibleWidget12parentObjectEv(
    const QAccessibleWidget *self) {
  return self->parentObject();
}

//  void QAccessibleWidget::addControllingSignal(const QString &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QAccessibleWidget20addControllingSignalERK7QString(
    QAccessibleWidget *self,
    const QString *signal) {
  self->addControllingSignal(*signal);
}

//  QAccessibleWidget as the QAccessibleActionInterface it is built on
extern "C" Q_DECL_EXPORT
QAccessibleActionInterface *ritual_cast_QAccessibleWidget_QAccessibleActionInterface(
    QAccessibleWidget *self) {
  return static_cast<QAccessibleActionInterface *>(self);
}

//  a Python function taken by a CuteQAccessibleWidget, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleWidget(
    QAccessibleWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleWidget *>(self)->take(key, call);
}

//  bool QAccessibleWidget::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QAccessibleWidget7isValidEv(
    const QAccessibleWidget *self) {
  return self->QAccessibleWidget::isValid();
}

//  QWindow *QAccessibleWidget::window() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_own_ZNK17QAccessibleWidget6windowEv(
    const QAccessibleWidget *self) {
  return self->QAccessibleWidget::window();
}

//  int QAccessibleWidget::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK17QAccessibleWidget10childCountEv(
    const QAccessibleWidget *self) {
  return self->QAccessibleWidget::childCount();
}

//  int QAccessibleWidget::indexOfChild(const QAccessibleInterface *child)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK17QAccessibleWidget12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleWidget *self,
    const QAccessibleInterface *child) {
  return self->QAccessibleWidget::indexOfChild(child);
}

//  QAccessibleInterface *QAccessibleWidget::focusChild() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK17QAccessibleWidget10focusChildEv(
    const QAccessibleWidget *self) {
  return self->QAccessibleWidget::focusChild();
}

//  QRect QAccessibleWidget::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK17QAccessibleWidget4rectEv(
    const QAccessibleWidget *self) {
  return new QRect(self->QAccessibleWidget::rect());
}

//  QAccessibleInterface *QAccessibleWidget::parent() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK17QAccessibleWidget6parentEv(
    const QAccessibleWidget *self) {
  return self->QAccessibleWidget::parent();
}

//  QAccessibleInterface *QAccessibleWidget::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK17QAccessibleWidget5childEi(
    const QAccessibleWidget *self,
    int index) {
  return self->QAccessibleWidget::child(index);
}

//  QString QAccessibleWidget::text(QAccessible::Text t) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK17QAccessibleWidget4textEN11QAccessible4TextE(
    const QAccessibleWidget *self,
    QAccessible::Text t) {
  return new QString(self->QAccessibleWidget::text(t));
}

//  QAccessible::Role QAccessibleWidget::role() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_own_ZNK17QAccessibleWidget4roleEv(
    const QAccessibleWidget *self) {
  return self->QAccessibleWidget::role();
}

//  QAccessible::State QAccessibleWidget::state() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_own_ZNK17QAccessibleWidget5stateEv(
    const QAccessibleWidget *self) {
  return new QAccessible::State(self->QAccessibleWidget::state());
}

//  QColor QAccessibleWidget::foregroundColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_own_ZNK17QAccessibleWidget15foregroundColorEv(
    const QAccessibleWidget *self) {
  return new QColor(self->QAccessibleWidget::foregroundColor());
}

//  QColor QAccessibleWidget::backgroundColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_own_ZNK17QAccessibleWidget15backgroundColorEv(
    const QAccessibleWidget *self) {
  return new QColor(self->QAccessibleWidget::backgroundColor());
}

//  void *QAccessibleWidget::interface_cast(QAccessible::InterfaceType t)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN17QAccessibleWidget14interface_castEN11QAccessible13InterfaceTypeE(
    QAccessibleWidget *self,
    QAccessible::InterfaceType t) {
  return self->QAccessibleWidget::interface_cast(t);
}

//  void QAccessibleWidget::doAction(const QString &actionName)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QAccessibleWidget8doActionERK7QString(
    QAccessibleWidget *self,
    const QString *actionName) {
  self->QAccessibleWidget::doAction(*actionName);
}

//  a QList<std::pair<QAccessibleInterface *, QAccessible::Relation>> a
//      ritual of QAccessibleWidget gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAccessibleWidget__QList_std_pair_QAccessibleInterface_QAccessible_Relation(
    QList<std::pair<QAccessibleInterface *, QAccessible::Relation>> *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)

//  reads the data member QAccessibleWidgetPrivate * QAccessibleWidget::d
extern "C" Q_DECL_EXPORT
QAccessibleWidgetPrivate *ritual_get_17QAccessibleWidget1d(
    QAccessibleWidget *self) {
  return self->d;
}

//  writes the data member QAccessibleWidgetPrivate * QAccessibleWidget::d
extern "C" Q_DECL_EXPORT
void ritual_set_17QAccessibleWidget1d(
    QAccessibleWidget *self,
    QAccessibleWidgetPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)

//  QStringList QAccessibleWidget::actionNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK17QAccessibleWidget11actionNamesEv(
    const QAccessibleWidget *self) {
  return new QList<QString>(self->QAccessibleWidget::actionNames());
}

//  QStringList QAccessibleWidget::keyBindingsForAction(const QString
//      &actionName) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK17QAccessibleWidget20keyBindingsForActionERK7QString(
    const QAccessibleWidget *self,
    const QString *actionName) {
  return new QList<QString>(
      self->QAccessibleWidget::keyBindingsForAction(
          *actionName));
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleWidget, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleWidget() {
  return new QMetaType(QMetaType::fromType<QAccessibleWidget>());
}

#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
