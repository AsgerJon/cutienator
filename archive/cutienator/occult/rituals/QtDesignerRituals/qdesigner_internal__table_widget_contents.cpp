//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  qdesigner_internal::TableWidgetContents::TableWidgetContents()
extern "C" Q_DECL_EXPORT
qdesigner_internal::TableWidgetContents *ritual_ZN18qdesigner_internal19TableWidgetContentsC1Ev() {
  return new qdesigner_internal::TableWidgetContents();
}

//  void qdesigner_internal::TableWidgetContents::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19TableWidgetContents5clearEv(
    qdesigner_internal::TableWidgetContents *self) {
  self->clear();
}

//  void qdesigner_internal::TableWidgetContents::fromTableWidget(const
//      QTableWidget *tableWidget, bool editor)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19TableWidgetContents15fromTableWidgetEPK12QTableWidgetb(
    qdesigner_internal::TableWidgetContents *self,
    const QTableWidget *tableWidget,
    bool editor) {
  self->fromTableWidget(tableWidget, editor);
}

//  void
//      qdesigner_internal::TableWidgetContents::applyToTableWidget(QTableWid
//      get *tableWidget, DesignerIconCache *iconCache, bool editor) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal19TableWidgetContents18applyToTableWidgetEP12QTableWidgetPNS_17DesignerIconCacheEb(
    const qdesigner_internal::TableWidgetContents *self,
    QTableWidget *tableWidget,
    qdesigner_internal::DesignerIconCache *iconCache,
    bool editor) {
  self->applyToTableWidget(tableWidget, iconCache, editor);
}

//  bool qdesigner_internal::TableWidgetContents::nonEmpty(const
//      QTableWidgetItem *item, int headerColumn)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal19TableWidgetContents8nonEmptyEPK16QTableWidgetItemi(
    const QTableWidgetItem *item,
    int headerColumn) {
  return qdesigner_internal::TableWidgetContents::nonEmpty(
      item,
      headerColumn);
}

//  QString qdesigner_internal::TableWidgetContents::defaultHeaderText(int i)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal19TableWidgetContents17defaultHeaderTextEi(
    int i) {
  return new QString(
      qdesigner_internal::TableWidgetContents::defaultHeaderText(
          i));
}

//  void qdesigner_internal::TableWidgetContents::insertHeaderItem(const
//      QTableWidgetItem *item, int i, ListContents *header, bool editor)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19TableWidgetContents16insertHeaderItemEPK16QTableWidgetItemiPNS_12ListContentsEb(
    const QTableWidgetItem *item,
    int i,
    qdesigner_internal::ListContents *header,
    bool editor) {
  qdesigner_internal::TableWidgetContents::insertHeaderItem(
      item,
      i,
      header,
      editor);
}

//  bool operator==(const TableWidgetContents &lhs, const TableWidgetContents
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_19TableWidgetContentsES2_(
    const qdesigner_internal::TableWidgetContents *lhs,
    const qdesigner_internal::TableWidgetContents *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const TableWidgetContents &lhs, const TableWidgetContents
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_19TableWidgetContentsES2_(
    const qdesigner_internal::TableWidgetContents *lhs,
    const qdesigner_internal::TableWidgetContents *rhs) {
  return operator!=(*lhs, *rhs);
}

//  qdesigner_internal::TableWidgetContents::~TableWidgetContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal19TableWidgetContentsD1Ev(
    qdesigner_internal::TableWidgetContents *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::TableWidgetContents::TableWidgetContents(const
//      qdesigner_internal::TableWidgetContents &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::TableWidgetContents *ritual_ZN18qdesigner_internal19TableWidgetContentsC1ERKS0_(
    const qdesigner_internal::TableWidgetContents *other) {
  return new qdesigner_internal::TableWidgetContents(*other);
}

//  reads the data member int
//      qdesigner_internal::TableWidgetContents::m_columnCount
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal19TableWidgetContents13m_columnCount(
    qdesigner_internal::TableWidgetContents *self) {
  return self->m_columnCount;
}

//  writes the data member int
//      qdesigner_internal::TableWidgetContents::m_columnCount
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19TableWidgetContents13m_columnCount(
    qdesigner_internal::TableWidgetContents *self,
    int value) {
  self->m_columnCount = value;
}

//  reads the data member int
//      qdesigner_internal::TableWidgetContents::m_rowCount
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal19TableWidgetContents10m_rowCount(
    qdesigner_internal::TableWidgetContents *self) {
  return self->m_rowCount;
}

//  writes the data member int
//      qdesigner_internal::TableWidgetContents::m_rowCount
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19TableWidgetContents10m_rowCount(
    qdesigner_internal::TableWidgetContents *self,
    int value) {
  self->m_rowCount = value;
}

//  reads the data member ListContents
//      qdesigner_internal::TableWidgetContents::m_horizontalHeader
extern "C" Q_DECL_EXPORT
qdesigner_internal::ListContents *ritual_get_18qdesigner_internal19TableWidgetContents18m_horizontalHeader(
    qdesigner_internal::TableWidgetContents *self) {
  return &self->m_horizontalHeader;
}

//  writes the data member ListContents
//      qdesigner_internal::TableWidgetContents::m_horizontalHeader
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19TableWidgetContents18m_horizontalHeader(
    qdesigner_internal::TableWidgetContents *self,
    const qdesigner_internal::ListContents *value) {
  self->m_horizontalHeader = *value;
}

//  reads the data member ListContents
//      qdesigner_internal::TableWidgetContents::m_verticalHeader
extern "C" Q_DECL_EXPORT
qdesigner_internal::ListContents *ritual_get_18qdesigner_internal19TableWidgetContents16m_verticalHeader(
    qdesigner_internal::TableWidgetContents *self) {
  return &self->m_verticalHeader;
}

//  writes the data member ListContents
//      qdesigner_internal::TableWidgetContents::m_verticalHeader
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal19TableWidgetContents16m_verticalHeader(
    qdesigner_internal::TableWidgetContents *self,
    const qdesigner_internal::ListContents *value) {
  self->m_verticalHeader = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::TableWidgetContents, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_TableWidgetContents() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::TableWidgetContents>());
}
