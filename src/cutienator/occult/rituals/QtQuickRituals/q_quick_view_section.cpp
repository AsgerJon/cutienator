//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicklistview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_listview)
#if QT_CONFIG(quick_listview)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquicklistview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickViewSection::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQuickViewSection10metaObjectEv(
    const QQuickViewSection *self) {
  return self->metaObject();
}

//  void *QQuickViewSection::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQuickViewSection11qt_metacastEPKc(
    QQuickViewSection *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickViewSection::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQuickViewSection11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickViewSection *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickViewSection::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickViewSection2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickViewSection::tr(s, c, n));
}

//  QQuickViewSection::QQuickViewSection(QQuickListView *parent)
extern "C" Q_DECL_EXPORT
QQuickViewSection *ritual_ZN17QQuickViewSectionC1EP14QQuickListView(
    QQuickListView *parent) {
  return new QQuickViewSection(parent);
}

//  QString QQuickViewSection::property() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QQuickViewSection8propertyEv(
    const QQuickViewSection *self) {
  return new QString(self->property());
}

//  void QQuickViewSection::setProperty(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection11setPropertyERK7QString(
    QQuickViewSection *self,
    const QString *a0) {
  self->setProperty(*a0);
}

//  SectionCriteria QQuickViewSection::criteria() const
extern "C" Q_DECL_EXPORT
QQuickViewSection::SectionCriteria ritual_ZNK17QQuickViewSection8criteriaEv(
    const QQuickViewSection *self) {
  return self->criteria();
}

//  void QQuickViewSection::setCriteria(SectionCriteria a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection11setCriteriaENS_15SectionCriteriaE(
    QQuickViewSection *self,
    QQuickViewSection::SectionCriteria a0) {
  self->setCriteria(a0);
}

//  QQmlComponent *QQuickViewSection::delegate() const
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_ZNK17QQuickViewSection8delegateEv(
    const QQuickViewSection *self) {
  return self->delegate();
}

//  void QQuickViewSection::setDelegate(QQmlComponent *delegate)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection11setDelegateEP13QQmlComponent(
    QQuickViewSection *self,
    QQmlComponent *delegate) {
  self->setDelegate(delegate);
}

//  QString QQuickViewSection::sectionString(const QString &value)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickViewSection13sectionStringERK7QString(
    QQuickViewSection *self,
    const QString *value) {
  return new QString(self->sectionString(*value));
}

//  int QQuickViewSection::labelPositioning() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQuickViewSection16labelPositioningEv(
    const QQuickViewSection *self) {
  return self->labelPositioning();
}

//  void QQuickViewSection::setLabelPositioning(int pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection19setLabelPositioningEi(
    QQuickViewSection *self,
    int pos) {
  self->setLabelPositioning(pos);
}

//  void QQuickViewSection::sectionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection15sectionsChangedEv(
    QQuickViewSection *self) {
  self->sectionsChanged();
}

//  void QQuickViewSection::propertyChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection15propertyChangedEv(
    QQuickViewSection *self) {
  self->propertyChanged();
}

//  void QQuickViewSection::criteriaChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection15criteriaChangedEv(
    QQuickViewSection *self) {
  self->criteriaChanged();
}

//  void QQuickViewSection::delegateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection15delegateChangedEv(
    QQuickViewSection *self) {
  self->delegateChanged();
}

//  void QQuickViewSection::labelPositioningChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewSection23labelPositioningChangedEv(
    QQuickViewSection *self) {
  self->labelPositioningChanged();
}

#endif  // QT_CONFIG(quick_listview)
#endif  // QT_CONFIG(quick_listview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_listview)
#if QT_CONFIG(quick_listview)

//  reads the data member QString QQuickViewSection::m_property
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickViewSection10m_property(
    QQuickViewSection *self) {
  return new QString(self->m_property);
}

//  writes the data member QString QQuickViewSection::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewSection10m_property(
    QQuickViewSection *self,
    const QString *value) {
  self->m_property = *value;
}

//  reads the data member SectionCriteria QQuickViewSection::m_criteria
extern "C" Q_DECL_EXPORT
QQuickViewSection::SectionCriteria ritual_get_17QQuickViewSection10m_criteria(
    QQuickViewSection *self) {
  return self->m_criteria;
}

//  writes the data member SectionCriteria QQuickViewSection::m_criteria
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewSection10m_criteria(
    QQuickViewSection *self,
    QQuickViewSection::SectionCriteria value) {
  self->m_criteria = value;
}

//  reads the data member QQmlComponent * QQuickViewSection::m_delegate
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_17QQuickViewSection10m_delegate(
    QQuickViewSection *self) {
  return self->m_delegate;
}

//  writes the data member QQmlComponent * QQuickViewSection::m_delegate
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewSection10m_delegate(
    QQuickViewSection *self,
    QQmlComponent *value) {
  self->m_delegate = value;
}

//  reads the data member int QQuickViewSection::m_labelPositioning
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickViewSection18m_labelPositioning(
    QQuickViewSection *self) {
  return self->m_labelPositioning;
}

//  writes the data member int QQuickViewSection::m_labelPositioning
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewSection18m_labelPositioning(
    QQuickViewSection *self,
    int value) {
  self->m_labelPositioning = value;
}

//  reads the data member QQuickListViewPrivate * QQuickViewSection::m_view
extern "C" Q_DECL_EXPORT
QQuickListViewPrivate *ritual_get_17QQuickViewSection6m_view(
    QQuickViewSection *self) {
  return self->m_view;
}

//  writes the data member QQuickListViewPrivate * QQuickViewSection::m_view
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewSection6m_view(
    QQuickViewSection *self,
    QQuickListViewPrivate *value) {
  self->m_view = value;
}

#endif  // QT_CONFIG(quick_listview)
#endif  // QT_CONFIG(quick_listview)
