//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/formlayoutmenu_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/formlayoutmenu_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *qdesigner_internal::FormLayoutMenu::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal14FormLayoutMenu10metaObjectEv(
    const qdesigner_internal::FormLayoutMenu *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::FormLayoutMenu::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal14FormLayoutMenu11qt_metacastEPKc(
    qdesigner_internal::FormLayoutMenu *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::FormLayoutMenu::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal14FormLayoutMenu11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::FormLayoutMenu *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::FormLayoutMenu::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal14FormLayoutMenu2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::FormLayoutMenu::tr(s, c, n));
}

//  qdesigner_internal::FormLayoutMenu::FormLayoutMenu(QObject *parent)
extern "C" Q_DECL_EXPORT
qdesigner_internal::FormLayoutMenu *ritual_ZN18qdesigner_internal14FormLayoutMenuC1EP7QObject(
    QObject *parent) {
  return new qdesigner_internal::FormLayoutMenu(parent);
}

//  void qdesigner_internal::FormLayoutMenu::populate(QWidget *w,
//      QDesignerFormWindowInterface *fw, ActionList &actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14FormLayoutMenu8populateEP7QWidgetP28QDesignerFormWindowInterfaceR5QListIP7QActionE(
    qdesigner_internal::FormLayoutMenu *self,
    QWidget *w,
    QDesignerFormWindowInterface *fw,
    qdesigner_internal::FormLayoutMenu::ActionList *actions) {
  self->populate(w, fw, *actions);
}

//  QAction *qdesigner_internal::FormLayoutMenu::preferredEditAction(QWidget
//      *w, QDesignerFormWindowInterface *fw)
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN18qdesigner_internal14FormLayoutMenu19preferredEditActionEP7QWidgetP28QDesignerFormWindowInterface(
    qdesigner_internal::FormLayoutMenu *self,
    QWidget *w,
    QDesignerFormWindowInterface *fw) {
  return self->preferredEditAction(w, fw);
}

//  void qdesigner_internal::FormLayoutMenu::slotAddRow()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14FormLayoutMenu10slotAddRowEv(
    qdesigner_internal::FormLayoutMenu *self) {
  self->slotAddRow();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAction *
//      qdesigner_internal::FormLayoutMenu::m_separator1
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal14FormLayoutMenu12m_separator1(
    qdesigner_internal::FormLayoutMenu *self) {
  return self->m_separator1;
}

//  writes the data member QAction *
//      qdesigner_internal::FormLayoutMenu::m_separator1
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14FormLayoutMenu12m_separator1(
    qdesigner_internal::FormLayoutMenu *self,
    QAction *value) {
  self->m_separator1 = value;
}

//  reads the data member QAction *
//      qdesigner_internal::FormLayoutMenu::m_populateFormAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal14FormLayoutMenu20m_populateFormAction(
    qdesigner_internal::FormLayoutMenu *self) {
  return self->m_populateFormAction;
}

//  writes the data member QAction *
//      qdesigner_internal::FormLayoutMenu::m_populateFormAction
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14FormLayoutMenu20m_populateFormAction(
    qdesigner_internal::FormLayoutMenu *self,
    QAction *value) {
  self->m_populateFormAction = value;
}

//  reads the data member QAction *
//      qdesigner_internal::FormLayoutMenu::m_separator2
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18qdesigner_internal14FormLayoutMenu12m_separator2(
    qdesigner_internal::FormLayoutMenu *self) {
  return self->m_separator2;
}

//  writes the data member QAction *
//      qdesigner_internal::FormLayoutMenu::m_separator2
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14FormLayoutMenu12m_separator2(
    qdesigner_internal::FormLayoutMenu *self,
    QAction *value) {
  self->m_separator2 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QWidget>
//      qdesigner_internal::FormLayoutMenu::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal14FormLayoutMenu8m_widget(
    qdesigner_internal::FormLayoutMenu *self) {
  return (self->m_widget).data();
}

//  writes the data member QPointer<QWidget>
//      qdesigner_internal::FormLayoutMenu::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal14FormLayoutMenu8m_widget(
    qdesigner_internal::FormLayoutMenu *self,
    QWidget *value) {
  self->m_widget = QPointer<QWidget>(value);
}
