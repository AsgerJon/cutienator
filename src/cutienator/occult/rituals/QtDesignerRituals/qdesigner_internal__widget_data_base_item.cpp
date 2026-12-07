//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/widgetdatabase_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/widgetdatabase_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  qdesigner_internal::WidgetDataBaseItem::WidgetDataBaseItem(const QString
//      &name, const QString &group)
extern "C" Q_DECL_EXPORT
qdesigner_internal::WidgetDataBaseItem *ritual_ZN18qdesigner_internal18WidgetDataBaseItemC1ERK7QStringS3_(
    const QString *name,
    const QString *group) {
  return new qdesigner_internal::WidgetDataBaseItem(*name, *group);
}

//  QString qdesigner_internal::WidgetDataBaseItem::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem4nameEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->name());
}

//  void qdesigner_internal::WidgetDataBaseItem::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem7setNameERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *name) {
  self->setName(*name);
}

//  QString qdesigner_internal::WidgetDataBaseItem::group() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem5groupEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->group());
}

//  void qdesigner_internal::WidgetDataBaseItem::setGroup(const QString
//      &group)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem8setGroupERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *group) {
  self->setGroup(*group);
}

//  QString qdesigner_internal::WidgetDataBaseItem::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem7toolTipEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->toolTip());
}

//  void qdesigner_internal::WidgetDataBaseItem::setToolTip(const QString
//      &toolTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem10setToolTipERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *toolTip) {
  self->setToolTip(*toolTip);
}

//  QString qdesigner_internal::WidgetDataBaseItem::whatsThis() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem9whatsThisEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->whatsThis());
}

//  void qdesigner_internal::WidgetDataBaseItem::setWhatsThis(const QString
//      &whatsThis)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem12setWhatsThisERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *whatsThis) {
  self->setWhatsThis(*whatsThis);
}

//  QString qdesigner_internal::WidgetDataBaseItem::includeFile() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem11includeFileEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->includeFile());
}

//  void qdesigner_internal::WidgetDataBaseItem::setIncludeFile(const QString
//      &includeFile)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem14setIncludeFileERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *includeFile) {
  self->setIncludeFile(*includeFile);
}

//  QIcon qdesigner_internal::WidgetDataBaseItem::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem4iconEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QIcon(self->icon());
}

//  void qdesigner_internal::WidgetDataBaseItem::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem7setIconERK5QIcon(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QIcon *icon) {
  self->setIcon(*icon);
}

//  bool qdesigner_internal::WidgetDataBaseItem::isCompat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal18WidgetDataBaseItem8isCompatEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return self->isCompat();
}

//  void qdesigner_internal::WidgetDataBaseItem::setCompat(bool compat)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem9setCompatEb(
    qdesigner_internal::WidgetDataBaseItem *self,
    bool compat) {
  self->setCompat(compat);
}

//  bool qdesigner_internal::WidgetDataBaseItem::isContainer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal18WidgetDataBaseItem11isContainerEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return self->isContainer();
}

//  void qdesigner_internal::WidgetDataBaseItem::setContainer(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem12setContainerEb(
    qdesigner_internal::WidgetDataBaseItem *self,
    bool b) {
  self->setContainer(b);
}

//  bool qdesigner_internal::WidgetDataBaseItem::isCustom() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal18WidgetDataBaseItem8isCustomEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return self->isCustom();
}

//  void qdesigner_internal::WidgetDataBaseItem::setCustom(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem9setCustomEb(
    qdesigner_internal::WidgetDataBaseItem *self,
    bool b) {
  self->setCustom(b);
}

//  QString qdesigner_internal::WidgetDataBaseItem::pluginPath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem10pluginPathEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->pluginPath());
}

//  void qdesigner_internal::WidgetDataBaseItem::setPluginPath(const QString
//      &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem13setPluginPathERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *path) {
  self->setPluginPath(*path);
}

//  bool qdesigner_internal::WidgetDataBaseItem::isPromoted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal18WidgetDataBaseItem10isPromotedEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return self->isPromoted();
}

//  void qdesigner_internal::WidgetDataBaseItem::setPromoted(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem11setPromotedEb(
    qdesigner_internal::WidgetDataBaseItem *self,
    bool b) {
  self->setPromoted(b);
}

//  QString qdesigner_internal::WidgetDataBaseItem::extends() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem7extendsEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->extends());
}

//  void qdesigner_internal::WidgetDataBaseItem::setExtends(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem10setExtendsERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *s) {
  self->setExtends(*s);
}

//  void
//      qdesigner_internal::WidgetDataBaseItem::setDefaultPropertyValues(cons
//      t QList<QVariant> &list)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem24setDefaultPropertyValuesERK5QListI8QVariantE(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QList<QVariant> *list) {
  self->setDefaultPropertyValues(*list);
}

//  QList<QVariant>
//      qdesigner_internal::WidgetDataBaseItem::defaultPropertyValues() const
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem21defaultPropertyValuesEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QList<QVariant>(self->defaultPropertyValues());
}

//  WidgetDataBaseItem *qdesigner_internal::WidgetDataBaseItem::clone(const
//      QDesignerWidgetDataBaseItemInterface *item)
extern "C" Q_DECL_EXPORT
qdesigner_internal::WidgetDataBaseItem *ritual_ZN18qdesigner_internal18WidgetDataBaseItem5cloneEPK36QDesignerWidgetDataBaseItemInterface(
    const QDesignerWidgetDataBaseItemInterface *item) {
  return qdesigner_internal::WidgetDataBaseItem::clone(item);
}

//  QString qdesigner_internal::WidgetDataBaseItem::baseClassName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem13baseClassNameEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->baseClassName());
}

//  void qdesigner_internal::WidgetDataBaseItem::setBaseClassName(const
//      QString &b)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem16setBaseClassNameERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *b) {
  self->setBaseClassName(*b);
}

//  QStringList qdesigner_internal::WidgetDataBaseItem::fakeSlots() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem9fakeSlotsEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QList<QString>(self->fakeSlots());
}

//  void qdesigner_internal::WidgetDataBaseItem::setFakeSlots(const
//      QStringList &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem12setFakeSlotsERK5QListI7QStringE(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QList<QString> *a0) {
  self->setFakeSlots(*a0);
}

//  QStringList qdesigner_internal::WidgetDataBaseItem::fakeSignals() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem11fakeSignalsEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QList<QString>(self->fakeSignals());
}

//  void qdesigner_internal::WidgetDataBaseItem::setFakeSignals(const
//      QStringList &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem14setFakeSignalsERK5QListI7QStringE(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QList<QString> *a0) {
  self->setFakeSignals(*a0);
}

//  QString qdesigner_internal::WidgetDataBaseItem::addPageMethod() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal18WidgetDataBaseItem13addPageMethodEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->addPageMethod());
}

//  void qdesigner_internal::WidgetDataBaseItem::setAddPageMethod(const
//      QString &m)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18WidgetDataBaseItem16setAddPageMethodERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *m) {
  self->setAddPageMethod(*m);
}

//  QString qdesigner_internal::WidgetDataBaseItem::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem4nameEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->qdesigner_internal::WidgetDataBaseItem::name());
}

//  void qdesigner_internal::WidgetDataBaseItem::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem7setNameERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *name) {
  self->qdesigner_internal::WidgetDataBaseItem::setName(*name);
}

//  QString qdesigner_internal::WidgetDataBaseItem::group() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem5groupEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->qdesigner_internal::WidgetDataBaseItem::group());
}

//  void qdesigner_internal::WidgetDataBaseItem::setGroup(const QString
//      &group)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem8setGroupERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *group) {
  self->qdesigner_internal::WidgetDataBaseItem::setGroup(*group);
}

//  QString qdesigner_internal::WidgetDataBaseItem::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem7toolTipEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(
      self->qdesigner_internal::WidgetDataBaseItem::toolTip());
}

//  void qdesigner_internal::WidgetDataBaseItem::setToolTip(const QString
//      &toolTip)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem10setToolTipERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *toolTip) {
  self->qdesigner_internal::WidgetDataBaseItem::setToolTip(*toolTip);
}

//  QString qdesigner_internal::WidgetDataBaseItem::whatsThis() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem9whatsThisEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(
      self->qdesigner_internal::WidgetDataBaseItem::whatsThis());
}

//  void qdesigner_internal::WidgetDataBaseItem::setWhatsThis(const QString
//      &whatsThis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem12setWhatsThisERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *whatsThis) {
  self->qdesigner_internal::WidgetDataBaseItem::setWhatsThis(*whatsThis);
}

//  QString qdesigner_internal::WidgetDataBaseItem::includeFile() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem11includeFileEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(
      self->qdesigner_internal::WidgetDataBaseItem::includeFile());
}

//  void qdesigner_internal::WidgetDataBaseItem::setIncludeFile(const QString
//      &includeFile)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem14setIncludeFileERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *includeFile) {
  self->qdesigner_internal::WidgetDataBaseItem::setIncludeFile(*includeFile);
}

//  QIcon qdesigner_internal::WidgetDataBaseItem::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem4iconEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QIcon(self->qdesigner_internal::WidgetDataBaseItem::icon());
}

//  void qdesigner_internal::WidgetDataBaseItem::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem7setIconERK5QIcon(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QIcon *icon) {
  self->qdesigner_internal::WidgetDataBaseItem::setIcon(*icon);
}

//  bool qdesigner_internal::WidgetDataBaseItem::isCompat() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem8isCompatEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return self->qdesigner_internal::WidgetDataBaseItem::isCompat();
}

//  void qdesigner_internal::WidgetDataBaseItem::setCompat(bool compat)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem9setCompatEb(
    qdesigner_internal::WidgetDataBaseItem *self,
    bool compat) {
  self->qdesigner_internal::WidgetDataBaseItem::setCompat(compat);
}

//  bool qdesigner_internal::WidgetDataBaseItem::isContainer() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem11isContainerEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return self->qdesigner_internal::WidgetDataBaseItem::isContainer();
}

//  void qdesigner_internal::WidgetDataBaseItem::setContainer(bool b)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem12setContainerEb(
    qdesigner_internal::WidgetDataBaseItem *self,
    bool b) {
  self->qdesigner_internal::WidgetDataBaseItem::setContainer(b);
}

//  bool qdesigner_internal::WidgetDataBaseItem::isCustom() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem8isCustomEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return self->qdesigner_internal::WidgetDataBaseItem::isCustom();
}

//  void qdesigner_internal::WidgetDataBaseItem::setCustom(bool b)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem9setCustomEb(
    qdesigner_internal::WidgetDataBaseItem *self,
    bool b) {
  self->qdesigner_internal::WidgetDataBaseItem::setCustom(b);
}

//  QString qdesigner_internal::WidgetDataBaseItem::pluginPath() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem10pluginPathEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(
      self->qdesigner_internal::WidgetDataBaseItem::pluginPath());
}

//  void qdesigner_internal::WidgetDataBaseItem::setPluginPath(const QString
//      &path)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem13setPluginPathERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *path) {
  self->qdesigner_internal::WidgetDataBaseItem::setPluginPath(*path);
}

//  bool qdesigner_internal::WidgetDataBaseItem::isPromoted() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem10isPromotedEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return self->qdesigner_internal::WidgetDataBaseItem::isPromoted();
}

//  void qdesigner_internal::WidgetDataBaseItem::setPromoted(bool b)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem11setPromotedEb(
    qdesigner_internal::WidgetDataBaseItem *self,
    bool b) {
  self->qdesigner_internal::WidgetDataBaseItem::setPromoted(b);
}

//  QString qdesigner_internal::WidgetDataBaseItem::extends() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK18qdesigner_internal18WidgetDataBaseItem7extendsEv(
    const qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(
      self->qdesigner_internal::WidgetDataBaseItem::extends());
}

//  void qdesigner_internal::WidgetDataBaseItem::setExtends(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal18WidgetDataBaseItem10setExtendsERK7QString(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *s) {
  self->qdesigner_internal::WidgetDataBaseItem::setExtends(*s);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem6m_name(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_name);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem6m_name(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_baseClassName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem15m_baseClassName(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_baseClassName);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_baseClassName
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem15m_baseClassName(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_baseClassName = *value;
}

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_group
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem7m_group(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_group);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_group
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem7m_group(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_group = *value;
}

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_toolTip
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem9m_toolTip(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_toolTip);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_toolTip
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem9m_toolTip(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_toolTip = *value;
}

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_whatsThis
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem11m_whatsThis(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_whatsThis);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_whatsThis
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem11m_whatsThis(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_whatsThis = *value;
}

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_includeFile
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem13m_includeFile(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_includeFile);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_includeFile
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem13m_includeFile(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_includeFile = *value;
}

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_pluginPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem12m_pluginPath(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_pluginPath);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_pluginPath
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem12m_pluginPath(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_pluginPath = *value;
}

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_extends
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem9m_extends(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_extends);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_extends
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem9m_extends(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_extends = *value;
}

//  reads the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_addPageMethod
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal18WidgetDataBaseItem15m_addPageMethod(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return new QString(self->m_addPageMethod);
}

//  writes the data member QString
//      qdesigner_internal::WidgetDataBaseItem::m_addPageMethod
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem15m_addPageMethod(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QString *value) {
  self->m_addPageMethod = *value;
}

//  reads the data member QIcon
//      qdesigner_internal::WidgetDataBaseItem::m_icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_18qdesigner_internal18WidgetDataBaseItem6m_icon(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return &self->m_icon;
}

//  writes the data member QIcon
//      qdesigner_internal::WidgetDataBaseItem::m_icon
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem6m_icon(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QIcon *value) {
  self->m_icon = *value;
}

//  reads the data member uint
//      qdesigner_internal::WidgetDataBaseItem::m_compat
extern "C" Q_DECL_EXPORT
uint ritual_get_18qdesigner_internal18WidgetDataBaseItem8m_compat(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return self->m_compat;
}

//  writes the data member uint
//      qdesigner_internal::WidgetDataBaseItem::m_compat
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem8m_compat(
    qdesigner_internal::WidgetDataBaseItem *self,
    uint value) {
  self->m_compat = value;
}

//  reads the data member uint
//      qdesigner_internal::WidgetDataBaseItem::m_container
extern "C" Q_DECL_EXPORT
uint ritual_get_18qdesigner_internal18WidgetDataBaseItem11m_container(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return self->m_container;
}

//  writes the data member uint
//      qdesigner_internal::WidgetDataBaseItem::m_container
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem11m_container(
    qdesigner_internal::WidgetDataBaseItem *self,
    uint value) {
  self->m_container = value;
}

//  reads the data member uint
//      qdesigner_internal::WidgetDataBaseItem::m_custom
extern "C" Q_DECL_EXPORT
uint ritual_get_18qdesigner_internal18WidgetDataBaseItem8m_custom(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return self->m_custom;
}

//  writes the data member uint
//      qdesigner_internal::WidgetDataBaseItem::m_custom
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem8m_custom(
    qdesigner_internal::WidgetDataBaseItem *self,
    uint value) {
  self->m_custom = value;
}

//  reads the data member uint
//      qdesigner_internal::WidgetDataBaseItem::m_promoted
extern "C" Q_DECL_EXPORT
uint ritual_get_18qdesigner_internal18WidgetDataBaseItem10m_promoted(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return self->m_promoted;
}

//  writes the data member uint
//      qdesigner_internal::WidgetDataBaseItem::m_promoted
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem10m_promoted(
    qdesigner_internal::WidgetDataBaseItem *self,
    uint value) {
  self->m_promoted = value;
}

//  reads the data member QList<QVariant>
//      qdesigner_internal::WidgetDataBaseItem::m_defaultPropertyValues
extern "C" Q_DECL_EXPORT
QList<QVariant> *ritual_get_18qdesigner_internal18WidgetDataBaseItem23m_defaultPropertyValues(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return &self->m_defaultPropertyValues;
}

//  writes the data member QList<QVariant>
//      qdesigner_internal::WidgetDataBaseItem::m_defaultPropertyValues
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem23m_defaultPropertyValues(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QList<QVariant> *value) {
  self->m_defaultPropertyValues = *value;
}

//  reads the data member QStringList
//      qdesigner_internal::WidgetDataBaseItem::m_fakeSlots
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18qdesigner_internal18WidgetDataBaseItem11m_fakeSlots(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return &self->m_fakeSlots;
}

//  writes the data member QStringList
//      qdesigner_internal::WidgetDataBaseItem::m_fakeSlots
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem11m_fakeSlots(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QList<QString> *value) {
  self->m_fakeSlots = *value;
}

//  reads the data member QStringList
//      qdesigner_internal::WidgetDataBaseItem::m_fakeSignals
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18qdesigner_internal18WidgetDataBaseItem13m_fakeSignals(
    qdesigner_internal::WidgetDataBaseItem *self) {
  return &self->m_fakeSignals;
}

//  writes the data member QStringList
//      qdesigner_internal::WidgetDataBaseItem::m_fakeSignals
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18WidgetDataBaseItem13m_fakeSignals(
    qdesigner_internal::WidgetDataBaseItem *self,
    const QList<QString> *value) {
  self->m_fakeSignals = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::WidgetDataBaseItem, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_WidgetDataBaseItem() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::WidgetDataBaseItem>());
}
