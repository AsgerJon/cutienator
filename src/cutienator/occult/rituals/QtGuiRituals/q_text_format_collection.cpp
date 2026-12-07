//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextformat_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextformat_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtextformat.h>
#include <QtGui/qfont.h>

//  QTextFormatCollection::QTextFormatCollection()
extern "C" Q_DECL_EXPORT
QTextFormatCollection *ritual_ZN21QTextFormatCollectionC1Ev() {
  return new QTextFormatCollection();
}

//  QTextFormatCollection::~QTextFormatCollection()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextFormatCollectionD1Ev(QTextFormatCollection *self) {
  delete self;
}

//  void QTextFormatCollection::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextFormatCollection5clearEv(QTextFormatCollection *self) {
  self->clear();
}

//  QTextFormat QTextFormatCollection::objectFormat(int objectIndex) const
extern "C" Q_DECL_EXPORT
QTextFormat *ritual_ZNK21QTextFormatCollection12objectFormatEi(
    const QTextFormatCollection *self,
    int objectIndex) {
  return new QTextFormat(self->objectFormat(objectIndex));
}

//  void QTextFormatCollection::setObjectFormat(int objectIndex, const
//      QTextFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextFormatCollection15setObjectFormatEiRK11QTextFormat(
    QTextFormatCollection *self,
    int objectIndex,
    const QTextFormat *format) {
  self->setObjectFormat(objectIndex, *format);
}

//  int QTextFormatCollection::objectFormatIndex(int objectIndex) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QTextFormatCollection17objectFormatIndexEi(
    const QTextFormatCollection *self,
    int objectIndex) {
  return self->objectFormatIndex(objectIndex);
}

//  void QTextFormatCollection::setObjectFormatIndex(int objectIndex, int
//      formatIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextFormatCollection20setObjectFormatIndexEii(
    QTextFormatCollection *self,
    int objectIndex,
    int formatIndex) {
  self->setObjectFormatIndex(objectIndex, formatIndex);
}

//  int QTextFormatCollection::createObjectIndex(const QTextFormat &f)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QTextFormatCollection17createObjectIndexERK11QTextFormat(
    QTextFormatCollection *self,
    const QTextFormat *f) {
  return self->createObjectIndex(*f);
}

//  int QTextFormatCollection::indexForFormat(const QTextFormat &f)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QTextFormatCollection14indexForFormatERK11QTextFormat(
    QTextFormatCollection *self,
    const QTextFormat *f) {
  return self->indexForFormat(*f);
}

//  bool QTextFormatCollection::hasFormatCached(const QTextFormat &format)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QTextFormatCollection15hasFormatCachedERK11QTextFormat(
    const QTextFormatCollection *self,
    const QTextFormat *format) {
  return self->hasFormatCached(*format);
}

//  QTextFormat QTextFormatCollection::format(int idx) const
extern "C" Q_DECL_EXPORT
QTextFormat *ritual_ZNK21QTextFormatCollection6formatEi(
    const QTextFormatCollection *self,
    int idx) {
  return new QTextFormat(self->format(idx));
}

//  QTextBlockFormat QTextFormatCollection::blockFormat(int index) const
extern "C" Q_DECL_EXPORT
QTextBlockFormat *ritual_ZNK21QTextFormatCollection11blockFormatEi(
    const QTextFormatCollection *self,
    int index) {
  return new QTextBlockFormat(self->blockFormat(index));
}

//  QTextCharFormat QTextFormatCollection::charFormat(int index) const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK21QTextFormatCollection10charFormatEi(
    const QTextFormatCollection *self,
    int index) {
  return new QTextCharFormat(self->charFormat(index));
}

//  QTextListFormat QTextFormatCollection::listFormat(int index) const
extern "C" Q_DECL_EXPORT
QTextListFormat *ritual_ZNK21QTextFormatCollection10listFormatEi(
    const QTextFormatCollection *self,
    int index) {
  return new QTextListFormat(self->listFormat(index));
}

//  QTextTableFormat QTextFormatCollection::tableFormat(int index) const
extern "C" Q_DECL_EXPORT
QTextTableFormat *ritual_ZNK21QTextFormatCollection11tableFormatEi(
    const QTextFormatCollection *self,
    int index) {
  return new QTextTableFormat(self->tableFormat(index));
}

//  QTextImageFormat QTextFormatCollection::imageFormat(int index) const
extern "C" Q_DECL_EXPORT
QTextImageFormat *ritual_ZNK21QTextFormatCollection11imageFormatEi(
    const QTextFormatCollection *self,
    int index) {
  return new QTextImageFormat(self->imageFormat(index));
}

//  int QTextFormatCollection::numFormats() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QTextFormatCollection10numFormatsEv(
    const QTextFormatCollection *self) {
  return self->numFormats();
}

//  QFont QTextFormatCollection::defaultFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK21QTextFormatCollection11defaultFontEv(
    const QTextFormatCollection *self) {
  return new QFont(self->defaultFont());
}

//  void QTextFormatCollection::setDefaultFont(const QFont &f)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextFormatCollection14setDefaultFontERK5QFont(
    QTextFormatCollection *self,
    const QFont *f) {
  self->setDefaultFont(*f);
}

//  void QTextFormatCollection::setSuperScriptBaseline(qreal baseline)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextFormatCollection22setSuperScriptBaselineEd(
    QTextFormatCollection *self,
    qreal baseline) {
  self->setSuperScriptBaseline(baseline);
}

//  void QTextFormatCollection::setSubScriptBaseline(qreal baseline)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextFormatCollection20setSubScriptBaselineEd(
    QTextFormatCollection *self,
    qreal baseline) {
  self->setSubScriptBaseline(baseline);
}

//  void QTextFormatCollection::setBaselineOffset(qreal baseline)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTextFormatCollection17setBaselineOffsetEd(
    QTextFormatCollection *self,
    qreal baseline) {
  self->setBaselineOffset(baseline);
}

//  QTextCharFormat QTextFormatCollection::defaultTextFormat() const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK21QTextFormatCollection17defaultTextFormatEv(
    const QTextFormatCollection *self) {
  return new QTextCharFormat(self->defaultTextFormat());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member FormatVector QTextFormatCollection::formats
extern "C" Q_DECL_EXPORT
QList<QTextFormat> *ritual_get_21QTextFormatCollection7formats(
    QTextFormatCollection *self) {
  return &self->formats;
}

//  writes the data member FormatVector QTextFormatCollection::formats
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextFormatCollection7formats(
    QTextFormatCollection *self,
    const QList<QTextFormat> *value) {
  self->formats = *value;
}

//  reads the data member QList<qint32> QTextFormatCollection::objFormats
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_21QTextFormatCollection10objFormats(
    QTextFormatCollection *self) {
  return &self->objFormats;
}

//  writes the data member QList<qint32> QTextFormatCollection::objFormats
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextFormatCollection10objFormats(
    QTextFormatCollection *self,
    const QList<int> *value) {
  self->objFormats = *value;
}

//  reads the data member QFont QTextFormatCollection::defaultFnt
extern "C" Q_DECL_EXPORT
QFont *ritual_get_21QTextFormatCollection10defaultFnt(
    QTextFormatCollection *self) {
  return &self->defaultFnt;
}

//  writes the data member QFont QTextFormatCollection::defaultFnt
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextFormatCollection10defaultFnt(
    QTextFormatCollection *self,
    const QFont *value) {
  self->defaultFnt = *value;
}

//  reads the data member QTextCharFormat
//      QTextFormatCollection::defaultFormat
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_get_21QTextFormatCollection13defaultFormat(
    QTextFormatCollection *self) {
  return &self->defaultFormat;
}

//  writes the data member QTextCharFormat
//      QTextFormatCollection::defaultFormat
extern "C" Q_DECL_EXPORT
void ritual_set_21QTextFormatCollection13defaultFormat(
    QTextFormatCollection *self,
    const QTextCharFormat *value) {
  self->defaultFormat = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextFormatCollection, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextFormatCollection() {
  return new QMetaType(QMetaType::fromType<QTextFormatCollection>());
}
