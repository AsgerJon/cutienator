//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomProperty, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomProperty::DomProperty()
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_property_new() {
  return new DomProperty();
}

//  DomProperty::~DomProperty()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_delete(DomProperty *self) {
  delete self;
}

//  void DomProperty::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_read(
    DomProperty *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomProperty::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_write(
    const DomProperty *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomProperty::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_property_hasAttributeName(const DomProperty *self) {
  return self->hasAttributeName();
}

//  QString DomProperty::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_property_attributeName(const DomProperty *self) {
  return new QString(self->attributeName());
}

//  void DomProperty::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setAttributeName(
    DomProperty *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomProperty::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_clearAttributeName(DomProperty *self) {
  self->clearAttributeName();
}

//  bool DomProperty::hasAttributeStdset() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_property_hasAttributeStdset(const DomProperty *self) {
  return self->hasAttributeStdset();
}

//  int DomProperty::attributeStdset() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_property_attributeStdset(const DomProperty *self) {
  return self->attributeStdset();
}

//  void DomProperty::setAttributeStdset(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setAttributeStdset(DomProperty *self, int a) {
  self->setAttributeStdset(a);
}

//  void DomProperty::clearAttributeStdset()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_clearAttributeStdset(DomProperty *self) {
  self->clearAttributeStdset();
}

//  Kind DomProperty::kind() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_property_kind(const DomProperty *self) {
  return int(self->kind());
}

//  QString DomProperty::elementBool() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_property_elementBool(const DomProperty *self) {
  return new QString(self->elementBool());
}

//  void DomProperty::setElementBool(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementBool(
    DomProperty *self,
    const QString *a) {
  self->setElementBool(*a);
}

//  DomColor * DomProperty::elementColor() const
extern "C" Q_DECL_EXPORT
DomColor *ritual_cute_dom_property_elementColor(const DomProperty *self) {
  return self->elementColor();
}

//  DomColor * DomProperty::takeElementColor()
extern "C" Q_DECL_EXPORT
DomColor *ritual_cute_dom_property_takeElementColor(DomProperty *self) {
  return self->takeElementColor();
}

//  void DomProperty::setElementColor(DomColor *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementColor(
    DomProperty *self,
    DomColor *a) {
  self->setElementColor(a);
}

//  QString DomProperty::elementCstring() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_property_elementCstring(const DomProperty *self) {
  return new QString(self->elementCstring());
}

//  void DomProperty::setElementCstring(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementCstring(
    DomProperty *self,
    const QString *a) {
  self->setElementCstring(*a);
}

//  int DomProperty::elementCursor() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_property_elementCursor(const DomProperty *self) {
  return self->elementCursor();
}

//  void DomProperty::setElementCursor(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementCursor(DomProperty *self, int a) {
  self->setElementCursor(a);
}

//  QString DomProperty::elementCursorShape() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_property_elementCursorShape(
    const DomProperty *self) {
  return new QString(self->elementCursorShape());
}

//  void DomProperty::setElementCursorShape(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementCursorShape(
    DomProperty *self,
    const QString *a) {
  self->setElementCursorShape(*a);
}

//  QString DomProperty::elementEnum() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_property_elementEnum(const DomProperty *self) {
  return new QString(self->elementEnum());
}

//  void DomProperty::setElementEnum(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementEnum(
    DomProperty *self,
    const QString *a) {
  self->setElementEnum(*a);
}

//  DomFont * DomProperty::elementFont() const
extern "C" Q_DECL_EXPORT
DomFont *ritual_cute_dom_property_elementFont(const DomProperty *self) {
  return self->elementFont();
}

//  DomFont * DomProperty::takeElementFont()
extern "C" Q_DECL_EXPORT
DomFont *ritual_cute_dom_property_takeElementFont(DomProperty *self) {
  return self->takeElementFont();
}

//  void DomProperty::setElementFont(DomFont *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementFont(DomProperty *self, DomFont *a) {
  self->setElementFont(a);
}

//  DomResourceIcon * DomProperty::elementIconSet() const
extern "C" Q_DECL_EXPORT
DomResourceIcon *ritual_cute_dom_property_elementIconSet(
    const DomProperty *self) {
  return self->elementIconSet();
}

//  DomResourceIcon * DomProperty::takeElementIconSet()
extern "C" Q_DECL_EXPORT
DomResourceIcon *ritual_cute_dom_property_takeElementIconSet(
    DomProperty *self) {
  return self->takeElementIconSet();
}

//  void DomProperty::setElementIconSet(DomResourceIcon *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementIconSet(
    DomProperty *self,
    DomResourceIcon *a) {
  self->setElementIconSet(a);
}

//  DomResourcePixmap * DomProperty::elementPixmap() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_property_elementPixmap(
    const DomProperty *self) {
  return self->elementPixmap();
}

//  DomResourcePixmap * DomProperty::takeElementPixmap()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_property_takeElementPixmap(
    DomProperty *self) {
  return self->takeElementPixmap();
}

//  void DomProperty::setElementPixmap(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementPixmap(
    DomProperty *self,
    DomResourcePixmap *a) {
  self->setElementPixmap(a);
}

//  DomPalette * DomProperty::elementPalette() const
extern "C" Q_DECL_EXPORT
DomPalette *ritual_cute_dom_property_elementPalette(
    const DomProperty *self) {
  return self->elementPalette();
}

//  DomPalette * DomProperty::takeElementPalette()
extern "C" Q_DECL_EXPORT
DomPalette *ritual_cute_dom_property_takeElementPalette(DomProperty *self) {
  return self->takeElementPalette();
}

//  void DomProperty::setElementPalette(DomPalette *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementPalette(
    DomProperty *self,
    DomPalette *a) {
  self->setElementPalette(a);
}

//  DomPoint * DomProperty::elementPoint() const
extern "C" Q_DECL_EXPORT
DomPoint *ritual_cute_dom_property_elementPoint(const DomProperty *self) {
  return self->elementPoint();
}

//  DomPoint * DomProperty::takeElementPoint()
extern "C" Q_DECL_EXPORT
DomPoint *ritual_cute_dom_property_takeElementPoint(DomProperty *self) {
  return self->takeElementPoint();
}

//  void DomProperty::setElementPoint(DomPoint *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementPoint(
    DomProperty *self,
    DomPoint *a) {
  self->setElementPoint(a);
}

//  DomRect * DomProperty::elementRect() const
extern "C" Q_DECL_EXPORT
DomRect *ritual_cute_dom_property_elementRect(const DomProperty *self) {
  return self->elementRect();
}

//  DomRect * DomProperty::takeElementRect()
extern "C" Q_DECL_EXPORT
DomRect *ritual_cute_dom_property_takeElementRect(DomProperty *self) {
  return self->takeElementRect();
}

//  void DomProperty::setElementRect(DomRect *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementRect(DomProperty *self, DomRect *a) {
  self->setElementRect(a);
}

//  QString DomProperty::elementSet() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_property_elementSet(const DomProperty *self) {
  return new QString(self->elementSet());
}

//  void DomProperty::setElementSet(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementSet(
    DomProperty *self,
    const QString *a) {
  self->setElementSet(*a);
}

//  DomLocale * DomProperty::elementLocale() const
extern "C" Q_DECL_EXPORT
DomLocale *ritual_cute_dom_property_elementLocale(const DomProperty *self) {
  return self->elementLocale();
}

//  DomLocale * DomProperty::takeElementLocale()
extern "C" Q_DECL_EXPORT
DomLocale *ritual_cute_dom_property_takeElementLocale(DomProperty *self) {
  return self->takeElementLocale();
}

//  void DomProperty::setElementLocale(DomLocale *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementLocale(
    DomProperty *self,
    DomLocale *a) {
  self->setElementLocale(a);
}

//  DomSizePolicy * DomProperty::elementSizePolicy() const
extern "C" Q_DECL_EXPORT
DomSizePolicy *ritual_cute_dom_property_elementSizePolicy(
    const DomProperty *self) {
  return self->elementSizePolicy();
}

//  DomSizePolicy * DomProperty::takeElementSizePolicy()
extern "C" Q_DECL_EXPORT
DomSizePolicy *ritual_cute_dom_property_takeElementSizePolicy(
    DomProperty *self) {
  return self->takeElementSizePolicy();
}

//  void DomProperty::setElementSizePolicy(DomSizePolicy *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementSizePolicy(
    DomProperty *self,
    DomSizePolicy *a) {
  self->setElementSizePolicy(a);
}

//  DomSize * DomProperty::elementSize() const
extern "C" Q_DECL_EXPORT
DomSize *ritual_cute_dom_property_elementSize(const DomProperty *self) {
  return self->elementSize();
}

//  DomSize * DomProperty::takeElementSize()
extern "C" Q_DECL_EXPORT
DomSize *ritual_cute_dom_property_takeElementSize(DomProperty *self) {
  return self->takeElementSize();
}

//  void DomProperty::setElementSize(DomSize *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementSize(DomProperty *self, DomSize *a) {
  self->setElementSize(a);
}

//  DomString * DomProperty::elementString() const
extern "C" Q_DECL_EXPORT
DomString *ritual_cute_dom_property_elementString(const DomProperty *self) {
  return self->elementString();
}

//  DomString * DomProperty::takeElementString()
extern "C" Q_DECL_EXPORT
DomString *ritual_cute_dom_property_takeElementString(DomProperty *self) {
  return self->takeElementString();
}

//  void DomProperty::setElementString(DomString *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementString(
    DomProperty *self,
    DomString *a) {
  self->setElementString(a);
}

//  DomStringList * DomProperty::elementStringList() const
extern "C" Q_DECL_EXPORT
DomStringList *ritual_cute_dom_property_elementStringList(
    const DomProperty *self) {
  return self->elementStringList();
}

//  DomStringList * DomProperty::takeElementStringList()
extern "C" Q_DECL_EXPORT
DomStringList *ritual_cute_dom_property_takeElementStringList(
    DomProperty *self) {
  return self->takeElementStringList();
}

//  void DomProperty::setElementStringList(DomStringList *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementStringList(
    DomProperty *self,
    DomStringList *a) {
  self->setElementStringList(a);
}

//  int DomProperty::elementNumber() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_property_elementNumber(const DomProperty *self) {
  return self->elementNumber();
}

//  void DomProperty::setElementNumber(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementNumber(DomProperty *self, int a) {
  self->setElementNumber(a);
}

//  float DomProperty::elementFloat() const
extern "C" Q_DECL_EXPORT
float ritual_cute_dom_property_elementFloat(const DomProperty *self) {
  return self->elementFloat();
}

//  void DomProperty::setElementFloat(float a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementFloat(DomProperty *self, float a) {
  self->setElementFloat(a);
}

//  double DomProperty::elementDouble() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_property_elementDouble(const DomProperty *self) {
  return self->elementDouble();
}

//  void DomProperty::setElementDouble(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementDouble(DomProperty *self, double a) {
  self->setElementDouble(a);
}

//  DomDate * DomProperty::elementDate() const
extern "C" Q_DECL_EXPORT
DomDate *ritual_cute_dom_property_elementDate(const DomProperty *self) {
  return self->elementDate();
}

//  DomDate * DomProperty::takeElementDate()
extern "C" Q_DECL_EXPORT
DomDate *ritual_cute_dom_property_takeElementDate(DomProperty *self) {
  return self->takeElementDate();
}

//  void DomProperty::setElementDate(DomDate *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementDate(DomProperty *self, DomDate *a) {
  self->setElementDate(a);
}

//  DomTime * DomProperty::elementTime() const
extern "C" Q_DECL_EXPORT
DomTime *ritual_cute_dom_property_elementTime(const DomProperty *self) {
  return self->elementTime();
}

//  DomTime * DomProperty::takeElementTime()
extern "C" Q_DECL_EXPORT
DomTime *ritual_cute_dom_property_takeElementTime(DomProperty *self) {
  return self->takeElementTime();
}

//  void DomProperty::setElementTime(DomTime *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementTime(DomProperty *self, DomTime *a) {
  self->setElementTime(a);
}

//  DomDateTime * DomProperty::elementDateTime() const
extern "C" Q_DECL_EXPORT
DomDateTime *ritual_cute_dom_property_elementDateTime(
    const DomProperty *self) {
  return self->elementDateTime();
}

//  DomDateTime * DomProperty::takeElementDateTime()
extern "C" Q_DECL_EXPORT
DomDateTime *ritual_cute_dom_property_takeElementDateTime(
    DomProperty *self) {
  return self->takeElementDateTime();
}

//  void DomProperty::setElementDateTime(DomDateTime *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementDateTime(
    DomProperty *self,
    DomDateTime *a) {
  self->setElementDateTime(a);
}

//  DomPointF * DomProperty::elementPointF() const
extern "C" Q_DECL_EXPORT
DomPointF *ritual_cute_dom_property_elementPointF(const DomProperty *self) {
  return self->elementPointF();
}

//  DomPointF * DomProperty::takeElementPointF()
extern "C" Q_DECL_EXPORT
DomPointF *ritual_cute_dom_property_takeElementPointF(DomProperty *self) {
  return self->takeElementPointF();
}

//  void DomProperty::setElementPointF(DomPointF *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementPointF(
    DomProperty *self,
    DomPointF *a) {
  self->setElementPointF(a);
}

//  DomRectF * DomProperty::elementRectF() const
extern "C" Q_DECL_EXPORT
DomRectF *ritual_cute_dom_property_elementRectF(const DomProperty *self) {
  return self->elementRectF();
}

//  DomRectF * DomProperty::takeElementRectF()
extern "C" Q_DECL_EXPORT
DomRectF *ritual_cute_dom_property_takeElementRectF(DomProperty *self) {
  return self->takeElementRectF();
}

//  void DomProperty::setElementRectF(DomRectF *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementRectF(
    DomProperty *self,
    DomRectF *a) {
  self->setElementRectF(a);
}

//  DomSizeF * DomProperty::elementSizeF() const
extern "C" Q_DECL_EXPORT
DomSizeF *ritual_cute_dom_property_elementSizeF(const DomProperty *self) {
  return self->elementSizeF();
}

//  DomSizeF * DomProperty::takeElementSizeF()
extern "C" Q_DECL_EXPORT
DomSizeF *ritual_cute_dom_property_takeElementSizeF(DomProperty *self) {
  return self->takeElementSizeF();
}

//  void DomProperty::setElementSizeF(DomSizeF *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementSizeF(
    DomProperty *self,
    DomSizeF *a) {
  self->setElementSizeF(a);
}

//  qlonglong DomProperty::elementLongLong() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_dom_property_elementLongLong(const DomProperty *self) {
  return self->elementLongLong();
}

//  void DomProperty::setElementLongLong(qlonglong a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementLongLong(
    DomProperty *self,
    long long a) {
  self->setElementLongLong(a);
}

//  DomChar * DomProperty::elementChar() const
extern "C" Q_DECL_EXPORT
DomChar *ritual_cute_dom_property_elementChar(const DomProperty *self) {
  return self->elementChar();
}

//  DomChar * DomProperty::takeElementChar()
extern "C" Q_DECL_EXPORT
DomChar *ritual_cute_dom_property_takeElementChar(DomProperty *self) {
  return self->takeElementChar();
}

//  void DomProperty::setElementChar(DomChar *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementChar(DomProperty *self, DomChar *a) {
  self->setElementChar(a);
}

//  DomUrl * DomProperty::elementUrl() const
extern "C" Q_DECL_EXPORT
DomUrl *ritual_cute_dom_property_elementUrl(const DomProperty *self) {
  return self->elementUrl();
}

//  DomUrl * DomProperty::takeElementUrl()
extern "C" Q_DECL_EXPORT
DomUrl *ritual_cute_dom_property_takeElementUrl(DomProperty *self) {
  return self->takeElementUrl();
}

//  void DomProperty::setElementUrl(DomUrl *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementUrl(DomProperty *self, DomUrl *a) {
  self->setElementUrl(a);
}

//  uint DomProperty::elementUInt() const
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_dom_property_elementUInt(const DomProperty *self) {
  return self->elementUInt();
}

//  void DomProperty::setElementUInt(uint a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementUInt(
    DomProperty *self,
    unsigned int a) {
  self->setElementUInt(a);
}

//  qulonglong DomProperty::elementULongLong() const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_dom_property_elementULongLong(
    const DomProperty *self) {
  return self->elementULongLong();
}

//  void DomProperty::setElementULongLong(qulonglong a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementULongLong(
    DomProperty *self,
    unsigned long long a) {
  self->setElementULongLong(a);
}

//  DomBrush * DomProperty::elementBrush() const
extern "C" Q_DECL_EXPORT
DomBrush *ritual_cute_dom_property_elementBrush(const DomProperty *self) {
  return self->elementBrush();
}

//  DomBrush * DomProperty::takeElementBrush()
extern "C" Q_DECL_EXPORT
DomBrush *ritual_cute_dom_property_takeElementBrush(DomProperty *self) {
  return self->takeElementBrush();
}

//  void DomProperty::setElementBrush(DomBrush *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_setElementBrush(
    DomProperty *self,
    DomBrush *a) {
  self->setElementBrush(a);
}
