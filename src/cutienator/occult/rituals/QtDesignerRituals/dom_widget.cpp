//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  DomWidget::DomWidget()
extern "C" Q_DECL_EXPORT
DomWidget *ritual_ZN9DomWidgetC1Ev() {
  return new DomWidget();
}

//  DomWidget::~DomWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidgetD1Ev(DomWidget *self) {
  delete self;
}

//  void DomWidget::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget4readER16QXmlStreamReader(
    DomWidget *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomWidget::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9DomWidget5writeER16QXmlStreamWriterRK7QString(
    const DomWidget *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomWidget::hasAttributeClass() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomWidget17hasAttributeClassEv(const DomWidget *self) {
  return self->hasAttributeClass();
}

//  QString DomWidget::attributeClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomWidget14attributeClassEv(const DomWidget *self) {
  return new QString(self->attributeClass());
}

//  void DomWidget::setAttributeClass(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget17setAttributeClassERK7QString(
    DomWidget *self,
    const QString *a) {
  self->setAttributeClass(*a);
}

//  void DomWidget::clearAttributeClass()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget19clearAttributeClassEv(DomWidget *self) {
  self->clearAttributeClass();
}

//  bool DomWidget::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomWidget16hasAttributeNameEv(const DomWidget *self) {
  return self->hasAttributeName();
}

//  QString DomWidget::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomWidget13attributeNameEv(const DomWidget *self) {
  return new QString(self->attributeName());
}

//  void DomWidget::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget16setAttributeNameERK7QString(
    DomWidget *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomWidget::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget18clearAttributeNameEv(DomWidget *self) {
  self->clearAttributeName();
}

//  bool DomWidget::hasAttributeNative() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomWidget18hasAttributeNativeEv(const DomWidget *self) {
  return self->hasAttributeNative();
}

//  bool DomWidget::attributeNative() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomWidget15attributeNativeEv(const DomWidget *self) {
  return self->attributeNative();
}

//  void DomWidget::setAttributeNative(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget18setAttributeNativeEb(DomWidget *self, bool a) {
  self->setAttributeNative(a);
}

//  void DomWidget::clearAttributeNative()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget20clearAttributeNativeEv(DomWidget *self) {
  self->clearAttributeNative();
}

//  QStringList DomWidget::elementClass() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK9DomWidget12elementClassEv(const DomWidget *self) {
  return new QList<QString>(self->elementClass());
}

//  void DomWidget::setElementClass(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget15setElementClassERK5QListI7QStringE(
    DomWidget *self,
    const QList<QString> *a) {
  self->setElementClass(*a);
}

//  QList<DomProperty *> DomWidget::elementProperty() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK9DomWidget15elementPropertyEv(
    const DomWidget *self) {
  return new QList<DomProperty *>(self->elementProperty());
}

//  void DomWidget::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget18setElementPropertyERK5QListIP11DomPropertyE(
    DomWidget *self,
    const QList<DomProperty *> *a) {
  self->setElementProperty(*a);
}

//  QList<DomProperty *> DomWidget::elementAttribute() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK9DomWidget16elementAttributeEv(
    const DomWidget *self) {
  return new QList<DomProperty *>(self->elementAttribute());
}

//  void DomWidget::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget19setElementAttributeERK5QListIP11DomPropertyE(
    DomWidget *self,
    const QList<DomProperty *> *a) {
  self->setElementAttribute(*a);
}

//  QList<DomRow *> DomWidget::elementRow() const
extern "C" Q_DECL_EXPORT
QList<DomRow *> *ritual_ZNK9DomWidget10elementRowEv(const DomWidget *self) {
  return new QList<DomRow *>(self->elementRow());
}

//  void DomWidget::setElementRow(const QList<DomRow *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget13setElementRowERK5QListIP6DomRowE(
    DomWidget *self,
    const QList<DomRow *> *a) {
  self->setElementRow(*a);
}

//  QList<DomColumn *> DomWidget::elementColumn() const
extern "C" Q_DECL_EXPORT
QList<DomColumn *> *ritual_ZNK9DomWidget13elementColumnEv(
    const DomWidget *self) {
  return new QList<DomColumn *>(self->elementColumn());
}

//  void DomWidget::setElementColumn(const QList<DomColumn *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget16setElementColumnERK5QListIP9DomColumnE(
    DomWidget *self,
    const QList<DomColumn *> *a) {
  self->setElementColumn(*a);
}

//  QList<DomItem *> DomWidget::elementItem() const
extern "C" Q_DECL_EXPORT
QList<DomItem *> *ritual_ZNK9DomWidget11elementItemEv(
    const DomWidget *self) {
  return new QList<DomItem *>(self->elementItem());
}

//  void DomWidget::setElementItem(const QList<DomItem *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget14setElementItemERK5QListIP7DomItemE(
    DomWidget *self,
    const QList<DomItem *> *a) {
  self->setElementItem(*a);
}

//  QList<DomLayout *> DomWidget::elementLayout() const
extern "C" Q_DECL_EXPORT
QList<DomLayout *> *ritual_ZNK9DomWidget13elementLayoutEv(
    const DomWidget *self) {
  return new QList<DomLayout *>(self->elementLayout());
}

//  void DomWidget::setElementLayout(const QList<DomLayout *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget16setElementLayoutERK5QListIP9DomLayoutE(
    DomWidget *self,
    const QList<DomLayout *> *a) {
  self->setElementLayout(*a);
}

//  QList<DomWidget *> DomWidget::elementWidget() const
extern "C" Q_DECL_EXPORT
QList<DomWidget *> *ritual_ZNK9DomWidget13elementWidgetEv(
    const DomWidget *self) {
  return new QList<DomWidget *>(self->elementWidget());
}

//  void DomWidget::setElementWidget(const QList<DomWidget *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget16setElementWidgetERK5QListIPS_E(
    DomWidget *self,
    const QList<DomWidget *> *a) {
  self->setElementWidget(*a);
}

//  QList<DomAction *> DomWidget::elementAction() const
extern "C" Q_DECL_EXPORT
QList<DomAction *> *ritual_ZNK9DomWidget13elementActionEv(
    const DomWidget *self) {
  return new QList<DomAction *>(self->elementAction());
}

//  void DomWidget::setElementAction(const QList<DomAction *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget16setElementActionERK5QListIP9DomActionE(
    DomWidget *self,
    const QList<DomAction *> *a) {
  self->setElementAction(*a);
}

//  QList<DomActionGroup *> DomWidget::elementActionGroup() const
extern "C" Q_DECL_EXPORT
QList<DomActionGroup *> *ritual_ZNK9DomWidget18elementActionGroupEv(
    const DomWidget *self) {
  return new QList<DomActionGroup *>(self->elementActionGroup());
}

//  void DomWidget::setElementActionGroup(const QList<DomActionGroup *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget21setElementActionGroupERK5QListIP14DomActionGroupE(
    DomWidget *self,
    const QList<DomActionGroup *> *a) {
  self->setElementActionGroup(*a);
}

//  QList<DomActionRef *> DomWidget::elementAddAction() const
extern "C" Q_DECL_EXPORT
QList<DomActionRef *> *ritual_ZNK9DomWidget16elementAddActionEv(
    const DomWidget *self) {
  return new QList<DomActionRef *>(self->elementAddAction());
}

//  void DomWidget::setElementAddAction(const QList<DomActionRef *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget19setElementAddActionERK5QListIP12DomActionRefE(
    DomWidget *self,
    const QList<DomActionRef *> *a) {
  self->setElementAddAction(*a);
}

//  QStringList DomWidget::elementZOrder() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK9DomWidget13elementZOrderEv(
    const DomWidget *self) {
  return new QList<QString>(self->elementZOrder());
}

//  void DomWidget::setElementZOrder(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomWidget16setElementZOrderERK5QListI7QStringE(
    DomWidget *self,
    const QList<QString> *a) {
  self->setElementZOrder(*a);
}

//  QList<DomWidget *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomWidget *> *ritual_list_make_DomWidget_ptr() {
  return new QList<DomWidget *>();
}

//  void QList<DomWidget *>::append(const DomWidget * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomWidget_ptr(
    QList<DomWidget *> *self,
    DomWidget *element) {
  self->append(element);
}

//  qsizetype QList<DomWidget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomWidget_ptr(const QList<DomWidget *> *self) {
  return self->size();
}

//  const DomWidget * &QList<DomWidget *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomWidget *ritual_list_at_DomWidget_ptr(
    const QList<DomWidget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomWidget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomWidget_ptr(QList<DomWidget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomWidget::m_attr_class
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomWidget12m_attr_class(DomWidget *self) {
  return new QString(self->m_attr_class);
}

//  writes the data member QString DomWidget::m_attr_class
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget12m_attr_class(
    DomWidget *self,
    const QString *value) {
  self->m_attr_class = *value;
}

//  reads the data member bool DomWidget::m_has_attr_class
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomWidget16m_has_attr_class(DomWidget *self) {
  return self->m_has_attr_class;
}

//  writes the data member bool DomWidget::m_has_attr_class
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget16m_has_attr_class(DomWidget *self, bool value) {
  self->m_has_attr_class = value;
}

//  reads the data member QString DomWidget::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomWidget11m_attr_name(DomWidget *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString DomWidget::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget11m_attr_name(
    DomWidget *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool DomWidget::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomWidget15m_has_attr_name(DomWidget *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool DomWidget::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget15m_has_attr_name(DomWidget *self, bool value) {
  self->m_has_attr_name = value;
}

//  reads the data member bool DomWidget::m_attr_native
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomWidget13m_attr_native(DomWidget *self) {
  return self->m_attr_native;
}

//  writes the data member bool DomWidget::m_attr_native
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget13m_attr_native(DomWidget *self, bool value) {
  self->m_attr_native = value;
}

//  reads the data member bool DomWidget::m_has_attr_native
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomWidget17m_has_attr_native(DomWidget *self) {
  return self->m_has_attr_native;
}

//  writes the data member bool DomWidget::m_has_attr_native
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget17m_has_attr_native(DomWidget *self, bool value) {
  self->m_has_attr_native = value;
}

//  reads the data member uint DomWidget::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_9DomWidget10m_children(DomWidget *self) {
  return self->m_children;
}

//  writes the data member uint DomWidget::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget10m_children(DomWidget *self, uint value) {
  self->m_children = value;
}

//  reads the data member QStringList DomWidget::m_class
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_9DomWidget7m_class(DomWidget *self) {
  return &self->m_class;
}

//  writes the data member QStringList DomWidget::m_class
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget7m_class(
    DomWidget *self,
    const QList<QString> *value) {
  self->m_class = *value;
}

//  reads the data member QList<DomProperty *> DomWidget::m_property
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_9DomWidget10m_property(DomWidget *self) {
  return &self->m_property;
}

//  writes the data member QList<DomProperty *> DomWidget::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget10m_property(
    DomWidget *self,
    const QList<DomProperty *> *value) {
  self->m_property = *value;
}

//  reads the data member QList<DomProperty *> DomWidget::m_attribute
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_9DomWidget11m_attribute(DomWidget *self) {
  return &self->m_attribute;
}

//  writes the data member QList<DomProperty *> DomWidget::m_attribute
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget11m_attribute(
    DomWidget *self,
    const QList<DomProperty *> *value) {
  self->m_attribute = *value;
}

//  reads the data member QList<DomRow *> DomWidget::m_row
extern "C" Q_DECL_EXPORT
QList<DomRow *> *ritual_get_9DomWidget5m_row(DomWidget *self) {
  return &self->m_row;
}

//  writes the data member QList<DomRow *> DomWidget::m_row
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget5m_row(
    DomWidget *self,
    const QList<DomRow *> *value) {
  self->m_row = *value;
}

//  reads the data member QList<DomColumn *> DomWidget::m_column
extern "C" Q_DECL_EXPORT
QList<DomColumn *> *ritual_get_9DomWidget8m_column(DomWidget *self) {
  return &self->m_column;
}

//  writes the data member QList<DomColumn *> DomWidget::m_column
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget8m_column(
    DomWidget *self,
    const QList<DomColumn *> *value) {
  self->m_column = *value;
}

//  reads the data member QList<DomItem *> DomWidget::m_item
extern "C" Q_DECL_EXPORT
QList<DomItem *> *ritual_get_9DomWidget6m_item(DomWidget *self) {
  return &self->m_item;
}

//  writes the data member QList<DomItem *> DomWidget::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget6m_item(
    DomWidget *self,
    const QList<DomItem *> *value) {
  self->m_item = *value;
}

//  reads the data member QList<DomLayout *> DomWidget::m_layout
extern "C" Q_DECL_EXPORT
QList<DomLayout *> *ritual_get_9DomWidget8m_layout(DomWidget *self) {
  return &self->m_layout;
}

//  writes the data member QList<DomLayout *> DomWidget::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget8m_layout(
    DomWidget *self,
    const QList<DomLayout *> *value) {
  self->m_layout = *value;
}

//  reads the data member QList<DomWidget *> DomWidget::m_widget
extern "C" Q_DECL_EXPORT
QList<DomWidget *> *ritual_get_9DomWidget8m_widget(DomWidget *self) {
  return &self->m_widget;
}

//  writes the data member QList<DomWidget *> DomWidget::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget8m_widget(
    DomWidget *self,
    const QList<DomWidget *> *value) {
  self->m_widget = *value;
}

//  reads the data member QList<DomAction *> DomWidget::m_action
extern "C" Q_DECL_EXPORT
QList<DomAction *> *ritual_get_9DomWidget8m_action(DomWidget *self) {
  return &self->m_action;
}

//  writes the data member QList<DomAction *> DomWidget::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget8m_action(
    DomWidget *self,
    const QList<DomAction *> *value) {
  self->m_action = *value;
}

//  reads the data member QList<DomActionGroup *> DomWidget::m_actionGroup
extern "C" Q_DECL_EXPORT
QList<DomActionGroup *> *ritual_get_9DomWidget13m_actionGroup(
    DomWidget *self) {
  return &self->m_actionGroup;
}

//  writes the data member QList<DomActionGroup *> DomWidget::m_actionGroup
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget13m_actionGroup(
    DomWidget *self,
    const QList<DomActionGroup *> *value) {
  self->m_actionGroup = *value;
}

//  reads the data member QList<DomActionRef *> DomWidget::m_addAction
extern "C" Q_DECL_EXPORT
QList<DomActionRef *> *ritual_get_9DomWidget11m_addAction(DomWidget *self) {
  return &self->m_addAction;
}

//  writes the data member QList<DomActionRef *> DomWidget::m_addAction
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget11m_addAction(
    DomWidget *self,
    const QList<DomActionRef *> *value) {
  self->m_addAction = *value;
}

//  reads the data member QStringList DomWidget::m_zOrder
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_9DomWidget8m_zOrder(DomWidget *self) {
  return &self->m_zOrder;
}

//  writes the data member QStringList DomWidget::m_zOrder
extern "C" Q_DECL_EXPORT
void ritual_set_9DomWidget8m_zOrder(
    DomWidget *self,
    const QList<QString> *value) {
  self->m_zOrder = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomWidget, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomWidget() {
  return new QMetaType(QMetaType::fromType<DomWidget>());
}

//  the QMetaType of QList<DomWidget *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomWidget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomWidget *>>());
}

//  the QMetaSequence of QList<DomWidget *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomWidget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomWidget *>>());
}
