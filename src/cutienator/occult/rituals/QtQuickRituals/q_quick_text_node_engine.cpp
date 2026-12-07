//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextnodeengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextnodeengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtextobject.h>
#include <QtCore/qpoint.h>
#include <QtGui/qcolor.h>
#include <QtCore/qrect.h>
#include <QtGui/qtextlayout.h>
#include <QtGui/qbrush.h>
#include <QtGui/qimage.h>
#include <QtGui/qtextformat.h>
#include <QtGui/qglyphrun.h>
#include <QtCore/QSpan>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#include <QtQuick/private/qquicktextnodeengine_p.h>
#include <QtCore/qpoint.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtGui/qrawfont.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qtextlayout.h>
#include <QtGui/qtextobject.h>
#include <QtGui/qtexttable.h>
#include <QtGui/qtextlist.h>
#include <QtGui/qimageiohandler.h>
#include <QtQuick/private/qquicktext_p.h>
#include <QtGui/private/qtextdocumentlayout_p.h>
#include <QtGui/private/qtextimagehandler_p.h>
#include <QtGui/private/qrawfont_p.h>
#include <QtGui/private/qglyphrun_p.h>
#include <QtQuick/private/qquickitem_p.h>
#include <QtQuick/private/qsgdistancefieldglyphnode_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 32, as local:qquicktextnodeengine.cpp:resolveUnderlineStyle
static QTextCharFormat::UnderlineStyle resolveUnderlineStyle(QTextCharFormat::UnderlineStyle style)
{
    if (style == QTextCharFormat::SpellCheckUnderline) {
        QPlatformTheme *theme = QGuiApplicationPrivate::platformTheme();
        if (theme) {
            style = QTextCharFormat::UnderlineStyle(
                    theme->themeHint(QPlatformTheme::SpellCheckUnderlineStyle).toInt());
        }
        if (style == QTextCharFormat::SpellCheckUnderline)
            style = QTextCharFormat::WaveUnderline;
    }

    switch (style) {
    case QTextCharFormat::NoUnderline:
    case QTextCharFormat::SingleUnderline:
    case QTextCharFormat::DashUnderline:
    case QTextCharFormat::DotLine:
    case QTextCharFormat::DashDotLine:
    case QTextCharFormat::DashDotDotLine:
    case QTextCharFormat::WaveUnderline:
        return style;
    default:
        qWarning("QQuickTextNodeEngine: unknown underline style %d, falling back to SingleUnderline",
                 int(style));
        return QTextCharFormat::SingleUnderline;
    }
}

//  from ../qtdeclarative/src/quick/scenegraph/qsgdistancefieldglyphnode.cpp, line 11, as _Z8lcSgTextv
inline const QLoggingCategory &lcSgText()
{
    static const QLoggingCategory category("qt.scenegraph.text");
    return category;
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 94, as _ZN20QQuickTextNodeEngine14BinaryTreeNode6insertEP15QVarLengthArrayIS0_Lx16EERK9QGlyphRunNS_14SelectionStateE6QFlagsINS_10DecorationEEN15QTextCharFormat14UnderlineStyleERK6QColorSF_SF_RK7QPointF
inline void QQuickTextNodeEngine::BinaryTreeNode::insert(QVarLengthArray<BinaryTreeNode, 16> *binaryTree, const QGlyphRun &glyphRun, SelectionState selectionState,
                                             Decorations decorations, QTextCharFormat::UnderlineStyle underlineStyle, const QColor &textColor,
                                             const QColor &backgroundColor, const QColor &decorationColor, const QPointF &position)
{
    QRectF searchRect = glyphRun.boundingRect();
    searchRect.translate(position);

    if (qFuzzyIsNull(searchRect.width()) || qFuzzyIsNull(searchRect.height()))
        return;

    if (glyphRun.underline() || underlineStyle != QTextCharFormat::NoUnderline)
        decorations |= Decoration::Underline;
    decorations |= (glyphRun.overline()  ? Decoration::Overline  : Decoration::NoDecoration);
    decorations |= (glyphRun.strikeOut() ? Decoration::StrikeOut : Decoration::NoDecoration);
    decorations |= (backgroundColor.isValid() ? Decoration::Background : Decoration::NoDecoration);

    qreal ascent = glyphRun.rawFont().ascent();
    insert(binaryTree, BinaryTreeNode(glyphRun,
                                      selectionState,
                                      searchRect,
                                      decorations,
                                      underlineStyle,
                                      textColor,
                                      backgroundColor,
                                      decorationColor,
                                      position,
                                      ascent));
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 123, as _ZN20QQuickTextNodeEngine14BinaryTreeNode6insertEP15QVarLengthArrayIS0_Lx16EERKS0_
inline void QQuickTextNodeEngine::BinaryTreeNode::insert(QVarLengthArray<BinaryTreeNode, 16> *binaryTree, const BinaryTreeNode &binaryTreeNode)
{
    int newIndex = binaryTree->size();
    binaryTree->append(binaryTreeNode);
    if (newIndex == 0)
        return;

    int searchIndex = 0;
    forever {
        BinaryTreeNode *node = binaryTree->data() + searchIndex;
        if (binaryTreeNode.boundingRect.left() < node->boundingRect.left()) {
            if (node->leftChildIndex < 0) {
                node->leftChildIndex = newIndex;
                break;
            } else {
                searchIndex = node->leftChildIndex;
            }
        } else {
            if (node->rightChildIndex < 0) {
                node->rightChildIndex = newIndex;
                break;
            } else {
                searchIndex = node->rightChildIndex;
            }
        }
    }
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 151, as _ZN20QQuickTextNodeEngine14BinaryTreeNode7inOrderERK15QVarLengthArrayIS0_Lx16EEPS1_IiLx256EEi
inline void QQuickTextNodeEngine::BinaryTreeNode::inOrder(const QVarLengthArray<BinaryTreeNode, 16> &binaryTree,
                                              QVarLengthArray<int> *sortedIndexes, int currentIndex)
{
    Q_ASSERT(currentIndex < binaryTree.size());

    const BinaryTreeNode *node = binaryTree.data() + currentIndex;
    if (node->leftChildIndex >= 0)
        inOrder(binaryTree, sortedIndexes, node->leftChildIndex);

    sortedIndexes->append(currentIndex);

    if (node->rightChildIndex >= 0)
        inOrder(binaryTree, sortedIndexes, node->rightChildIndex);
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 68, as _ZN20QQuickTextNodeEngine14BinaryTreeNodeC1ERK9QGlyphRunNS_14SelectionStateERK6QRectFRK6QFlagsINS_10DecorationEEN15QTextCharFormat14UnderlineStyleERK6QColorSH_SH_RK7QPointFd
inline QQuickTextNodeEngine::BinaryTreeNode::BinaryTreeNode(const QGlyphRun &g,
                                                     SelectionState selState,
                                                     const QRectF &brect,
                                                     const Decorations &decs,
                                                     QTextCharFormat::UnderlineStyle us,
                                                     const QColor &c,
                                                     const QColor &bc, const QColor &dc,
                                                     const QPointF &pos, qreal a)
    : glyphRun(g)
    , boundingRect(brect)
    , selectionState(selState)
    , clipNode(nullptr)
    , decorations(decs)
    , underlineStyle(us)
    , color(c)
    , backgroundColor(bc)
    , decorationColor(dc)
    , position(pos)
    , ascent(a)
    , leftChildIndex(-1)
    , rightChildIndex(-1)
{
    QGlyphRunPrivate *d = QGlyphRunPrivate::get(g);
    ranges.append(std::make_pair(d->textRangeStart, d->textRangeEnd));
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 1032, as _ZN20QQuickTextNodeEngine12addTextBlockEP13QTextDocumentRK10QTextBlockRK7QPointFRK6QColorSA_iiRK6QRectF
inline void QQuickTextNodeEngine::addTextBlock(QTextDocument *textDocument, const QTextBlock &block, const QPointF &position,
                                        const QColor &textColor, const QColor &anchorColor, int selectionStart, int selectionEnd, const QRectF &viewport)
{
    Q_ASSERT(textDocument);
#if QT_CONFIG(im)
    int preeditLength = block.isValid() ? block.layout()->preeditAreaText().size() : 0;
    int preeditPosition = block.isValid() ? block.layout()->preeditAreaPosition() : -1;
#endif

    setCurrentTextDirection(block.textDirection());

    QVarLengthArray<QTextLayout::FormatRange> colorChanges;
    mergeFormats(block.layout(), &colorChanges);

    const QTextCharFormat charFormat = block.charFormat();
    const QRectF blockBoundingRect = textDocument->documentLayout()->blockBoundingRect(block).translated(position);
    if (viewport.isValid()) {
        if (!blockBoundingRect.intersects(viewport))
            return;
        qCDebug(lcSgText) << "adding block with length" << block.length() << ':' << blockBoundingRect << "in viewport" << viewport;
    }

    if (charFormat.background().style() != Qt::NoBrush)
        m_backgrounds.append(std::make_pair(blockBoundingRect, charFormat.background().color()));

    if (QTextList *textList = block.textList()) {
        QPointF pos = blockBoundingRect.topLeft();
        QTextLayout *layout = block.layout();
        if (layout->lineCount() > 0) {
            QTextLine firstLine = layout->lineAt(0);
            Q_ASSERT(firstLine.isValid());

            setCurrentLine(firstLine);

            QRectF textRect = firstLine.naturalTextRect();
            pos += textRect.topLeft();
            if (block.textDirection() == Qt::RightToLeft)
                pos.rx() += textRect.width();

            QFont font(charFormat.font());
            QFontMetricsF fontMetrics(font);
            QTextListFormat listFormat = textList->format();

            QString listItemBullet;
            switch (listFormat.style()) {
            case QTextListFormat::ListCircle:
                listItemBullet = QChar(0x25E6); // White bullet
                break;
            case QTextListFormat::ListSquare:
                listItemBullet = QChar(0x25AA); // Black small square
                break;
            case QTextListFormat::ListDecimal:
            case QTextListFormat::ListLowerAlpha:
            case QTextListFormat::ListUpperAlpha:
            case QTextListFormat::ListLowerRoman:
            case QTextListFormat::ListUpperRoman:
                listItemBullet = textList->itemText(block);
                break;
            default:
                listItemBullet = QChar(0x2022); // Black bullet
                break;
            };

            switch (block.blockFormat().marker()) {
            case QTextBlockFormat::MarkerType::Checked:
                listItemBullet = QChar(0x2612); // Checked checkbox
                break;
            case QTextBlockFormat::MarkerType::Unchecked:
                listItemBullet = QChar(0x2610); // Unchecked checkbox
                break;
            case QTextBlockFormat::MarkerType::NoMarker:
                break;
            }

            QSizeF size(fontMetrics.horizontalAdvance(listItemBullet), fontMetrics.height());
            qreal xoff = fontMetrics.horizontalAdvance(QLatin1Char(' '));
            if (block.textDirection() == Qt::LeftToRight)
                xoff = -xoff - size.width();

            QTextLayout layout;
            layout.setFont(font);
            layout.setText(listItemBullet); // Bullet
            layout.beginLayout();
            QTextLine line = layout.createLine();
            line.setPosition(QPointF(0, 0));
            layout.endLayout();

            // Align the marker to the first line's baseline, so it does not float
            // above taller content such as an inline image or a larger font.
            const qreal baselineOffset = firstLine.ascent() - line.ascent();
            setPosition(pos + QPointF(xoff, baselineOffset));

            // set the color for the bullets, instead of using the previous QTextBlock's color.
            if (charFormat.foreground().style() == Qt::NoBrush)
                setTextColor(textColor);
            else
                setTextColor(charFormat.foreground().color());

            const QList<QGlyphRun> glyphRuns = layout.glyphRuns();
            for (const auto &e : glyphRuns)
                addUnselectedGlyphs(e);
        }
    }

    int textPos = block.position();
    QTextBlock::iterator blockIterator = block.begin();

    while (!blockIterator.atEnd()) {
        QTextFragment fragment = blockIterator.fragment();
        QString text = fragment.text();
        if (text.isEmpty())
            continue;

        QTextCharFormat charFormat = fragment.charFormat();
        QFont font(charFormat.font());
        QFontMetricsF fontMetrics(font);

        int fontHeight = fontMetrics.descent() + fontMetrics.ascent();
        int valign = charFormat.verticalAlignment();
        if (valign == QTextCharFormat::AlignSuperScript)
            setPosition(QPointF(blockBoundingRect.x(), blockBoundingRect.y() - fontHeight / 2));
        else if (valign == QTextCharFormat::AlignSubScript)
            setPosition(QPointF(blockBoundingRect.x(), blockBoundingRect.y() + fontHeight / 6));
        else
            setPosition(blockBoundingRect.topLeft());

        if (text.contains(QChar::ObjectReplacementCharacter) && charFormat.objectType() != QTextFormat::NoObject) {
            QTextFrame *frame = qobject_cast<QTextFrame *>(textDocument->objectForFormat(charFormat));
            if (!frame || frame->frameFormat().position() == QTextFrameFormat::InFlow) {
                int blockRelativePosition = textPos - block.position();
                QTextLine line = block.layout()->lineForTextPosition(blockRelativePosition);
                if (!currentLine().isValid()
                        || line.lineNumber() != currentLine().lineNumber()) {
                    setCurrentLine(line);
                }

                QQuickTextNodeEngine::SelectionState selectionState =
                        (selectionStart < textPos + text.size()
                         && selectionEnd >= textPos)
                        ? QQuickTextNodeEngine::Selected
                        : QQuickTextNodeEngine::Unselected;

                addTextObject(block, QPointF(), charFormat, selectionState, textDocument, textPos);
            }
            textPos += text.size();
        } else {
            if (charFormat.foreground().style() != Qt::NoBrush)
                setTextColor(charFormat.foreground().color());
            else if (charFormat.isAnchor())
                setTextColor(anchorColor);
            else
                setTextColor(textColor);

            int fragmentEnd = textPos + fragment.length();
#if QT_CONFIG(im)
            if (preeditPosition >= 0
                    && (preeditPosition + block.position()) >= textPos
                    && (preeditPosition + block.position()) <= fragmentEnd) {
                fragmentEnd += preeditLength;
            }
#endif
            if (charFormat.background().style() != Qt::NoBrush
                || charFormat.hasProperty(QTextFormat::TextUnderlineColor)
                || charFormat.hasProperty(QTextFormat::TextUnderlineStyle)) {
                QTextLayout::FormatRange additionalFormat;
                additionalFormat.start = textPos - block.position();
                additionalFormat.length = fragmentEnd - textPos;
                additionalFormat.format = charFormat;
                colorChanges << additionalFormat;
            }

            textPos = addText(block, charFormat, textColor, colorChanges, textPos, fragmentEnd,
                                                 selectionStart, selectionEnd);
        }

        ++blockIterator;
    }

#if QT_CONFIG(im)
    if (preeditLength >= 0 && textPos <= block.position() + preeditPosition) {
        setPosition(blockBoundingRect.topLeft());
        textPos = block.position() + preeditPosition;
        QTextLine line = block.layout()->lineForTextPosition(preeditPosition);
        if (!currentLine().isValid()
                || line.lineNumber() != currentLine().lineNumber()) {
            setCurrentLine(line);
        }
        textPos = addText(block, block.charFormat(), textColor, colorChanges,
                                             textPos, textPos + preeditLength,
                                             selectionStart, selectionEnd);
    }
#endif

    // Add block decorations (so far only horizontal rules)
    if (block.blockFormat().hasProperty(QTextFormat::BlockTrailingHorizontalRulerWidth)) {
        auto ruleLength = qvariant_cast<QTextLength>(block.blockFormat().property(QTextFormat::BlockTrailingHorizontalRulerWidth));
        QRectF ruleRect(0, 0, ruleLength.value(blockBoundingRect.width()), 1);
        ruleRect.moveCenter(blockBoundingRect.center());
        const QColor ruleColor = block.blockFormat().hasProperty(QTextFormat::BackgroundBrush)
                               ? qvariant_cast<QBrush>(block.blockFormat().property(QTextFormat::BackgroundBrush)).color()
                               : m_textColor;
        m_lines.append(TextDecoration(QQuickTextNodeEngine::Unselected, ruleRect, ruleColor));
    }

    setCurrentLine(QTextLine()); // Reset current line because the text layout changed
    m_hasContents = true;
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 693, as _ZN20QQuickTextNodeEngine9addBorderERK6QRectFdN16QTextFrameFormat11BorderStyleERK6QBrush
inline void QQuickTextNodeEngine::addBorder(const QRectF &rect, qreal border,
                                     QTextFrameFormat::BorderStyle borderStyle,
                                     const QBrush &borderBrush)
{
    const QColor &color = borderBrush.color();

    // Currently we don't support other styles than solid
    Q_UNUSED(borderStyle);

    m_backgrounds.append(std::make_pair(QRectF(rect.left(), rect.top(), border, rect.height() + border), color));
    m_backgrounds.append(std::make_pair(QRectF(rect.left() + border, rect.top(), rect.width(), border), color));
    m_backgrounds.append(std::make_pair(QRectF(rect.right(), rect.top() + border, border, rect.height() - border), color));
    m_backgrounds.append(std::make_pair(QRectF(rect.left() + border, rect.bottom(), rect.width(), border), color));
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 708, as _ZN20QQuickTextNodeEngine19addFrameDecorationsEP13QTextDocumentP10QTextFrame
inline void QQuickTextNodeEngine::addFrameDecorations(QTextDocument *document, QTextFrame *frame)
{
    QTextDocumentLayout *documentLayout = qobject_cast<QTextDocumentLayout *>(document->documentLayout());
    if (Q_UNLIKELY(!documentLayout))
        return;

    QTextFrameFormat frameFormat = frame->format().toFrameFormat();
    QTextTable *table = qobject_cast<QTextTable *>(frame);

    QRectF boundingRect = table == nullptr
            ? documentLayout->frameBoundingRect(frame)
            : documentLayout->tableBoundingRect(table);

    QBrush bg = frame->frameFormat().background();
    if (bg.style() != Qt::NoBrush)
        m_backgrounds.append(std::make_pair(boundingRect, bg.color()));

    if (!frameFormat.hasProperty(QTextFormat::FrameBorder))
        return;

    qreal borderWidth = frameFormat.border();
    if (qFuzzyIsNull(borderWidth))
        return;

    QBrush borderBrush = frameFormat.borderBrush();
    QTextFrameFormat::BorderStyle borderStyle = frameFormat.borderStyle();
    if (borderStyle == QTextFrameFormat::BorderStyle_None)
        return;

    const auto collapsed = table->format().borderCollapse();

    if (!collapsed) {
        addBorder(boundingRect.adjusted(frameFormat.leftMargin(), frameFormat.topMargin(),
                                        -frameFormat.rightMargin() - borderWidth,
                                        -frameFormat.bottomMargin() - borderWidth),
                  borderWidth, borderStyle, borderBrush);
    }
    if (table != nullptr) {
        int rows = table->rows();
        int columns = table->columns();

        for (int row=0; row<rows; ++row) {
            for (int column=0; column<columns; ++column) {
                QTextTableCell cell = table->cellAt(row, column);

                QRectF cellRect = documentLayout->tableCellBoundingRect(table, cell);
                addBorder(cellRect.adjusted(-borderWidth, -borderWidth, collapsed ? -borderWidth : 0, collapsed ? -borderWidth : 0), borderWidth,
                          borderStyle, borderBrush);
            }
        }
    }
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 453, as _ZN20QQuickTextNodeEngine8addImageERK6QRectFRK6QImagedNS_14SelectionStateEN16QTextFrameFormat8PositionE
inline void QQuickTextNodeEngine::addImage(const QRectF &rect, const QImage &image, qreal ascent,
                                    SelectionState selectionState,
                                    QTextFrameFormat::Position layoutPosition)
{
    QRectF searchRect = rect;
    if (layoutPosition == QTextFrameFormat::InFlow) {
        if (m_currentLineTree.isEmpty()) {
            qreal y = m_currentLine.ascent() - ascent;
            if (m_currentTextDirection == Qt::RightToLeft)
                searchRect.moveTopRight(m_position + m_currentLine.rect().topRight() + QPointF(0, y));
            else
                searchRect.moveTopLeft(m_position + m_currentLine.position() + QPointF(0, y));
        } else {
            const BinaryTreeNode *lastNode = m_currentLineTree.data() + m_currentLineTree.size() - 1;
            if (lastNode->glyphRun.isRightToLeft()) {
                QPointF lastPos = lastNode->boundingRect.topLeft();
                searchRect.moveTopRight(lastPos - QPointF(0, ascent - lastNode->ascent));
            } else {
                QPointF lastPos = lastNode->boundingRect.topRight();
                searchRect.moveTopLeft(lastPos - QPointF(0, ascent - lastNode->ascent));
            }
        }
    }

    BinaryTreeNode::insert(&m_currentLineTree, searchRect, image, ascent, selectionState);
    m_hasContents = true;
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 167, as _ZN20QQuickTextNodeEngine7addTextERK10QTextBlockRK15QTextCharFormatRK6QColorRK15QVarLengthArrayIN11QTextLayout11FormatRangeELx256EEiiii
inline int QQuickTextNodeEngine::addText(const QTextBlock &block,
                                  const QTextCharFormat &charFormat,
                                  const QColor &textColor,
                                  const QVarLengthArray<QTextLayout::FormatRange> &colorChanges,
                                  int textPos, int fragmentEnd,
                                  int selectionStart, int selectionEnd)
{
    if (charFormat.foreground().style() != Qt::NoBrush)
        setTextColor(charFormat.foreground().color());
    else
        setTextColor(textColor);

    while (textPos < fragmentEnd) {
        int blockRelativePosition = textPos - block.position();
        QTextLine line = block.layout()->lineForTextPosition(blockRelativePosition);
        if (!line.isValid())
            break;
        if (!currentLine().isValid()
                || line.lineNumber() != currentLine().lineNumber()) {
            setCurrentLine(line);
        }

        Q_ASSERT(line.textLength() > 0);
        int lineEnd = line.textStart() + block.position() + line.textLength();

        int len = qMin(lineEnd - textPos, fragmentEnd - textPos);
        Q_ASSERT(len > 0);

        int currentStepEnd = textPos + len;

        addGlyphsForRanges(colorChanges,
                           textPos - block.position(),
                           currentStepEnd - block.position(),
                           selectionStart - block.position(),
                           selectionEnd - block.position());

        textPos = currentStepEnd;
    }
    return textPos;
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 481, as _ZN20QQuickTextNodeEngine13addTextObjectERK10QTextBlockRK7QPointFRK15QTextCharFormatNS_14SelectionStateEP13QTextDocumentiN16QTextFrameFormat8PositionE
inline void QQuickTextNodeEngine::addTextObject(const QTextBlock &block, const QPointF &position, const QTextCharFormat &format,
                                         SelectionState selectionState,
                                         QTextDocument *textDocument, int pos,
                                         QTextFrameFormat::Position layoutPosition)
{
    QTextObjectInterface *handler = textDocument->documentLayout()->handlerForObject(format.objectType());
    if (handler != nullptr) {
        QImage image;
        QSizeF size = handler->intrinsicSize(textDocument, pos, format);

        if (format.objectType() == QTextFormat::ImageObject) {
            QTextImageFormat imageFormat = format.toImageFormat();
            QTextImageHandler *imageHandler = static_cast<QTextImageHandler *>(handler);
            image = imageHandler->image(textDocument, imageFormat);
        }

        if (image.isNull()) {
            if (QImageIOHandler::allocateImage((size * m_devicePixelRatio).toSize(),
                                               QImage::Format_ARGB32_Premultiplied,
                                               &image)) {
                image.setDevicePixelRatio(m_devicePixelRatio);
                image.fill(Qt::transparent);
                {
                    QPainter painter(&image);
                    handler->drawObject(&painter, QRectF({}, size), textDocument, pos, format);
                }
            }
        }

        // Use https://developer.mozilla.org/de/docs/Web/CSS/vertical-align as a reference
        // The top/bottom positions are supposed to be higher/lower than the text and reference
        // the line height, not the text height (using QFontMetrics)
        qreal ascent;
        QTextLine line = block.layout()->lineForTextPosition(pos - block.position());
        switch (format.verticalAlignment())
        {
        case QTextCharFormat::AlignTop:
            ascent = line.ascent();
            break;
        case QTextCharFormat::AlignMiddle:
            //       Middlepoint of line (height - descent) + Half object height
            ascent = (line.ascent() + line.descent()) / 2 - line.descent() + size.height() / 2;
            break;
        case QTextCharFormat::AlignBottom:
            ascent = size.height() - line.descent();
            break;
        case QTextCharFormat::AlignBaseline: {
            QFontMetricsF m(format.font());
            ascent = size.height() - m.descent();
            break;
        }
        default:
            ascent = size.height();
        }

        addImage(QRectF(position, size), image, ascent, selectionState, layoutPosition);
    }
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 553, as _ZN20QQuickTextNodeEngine17addSelectedGlyphsERK9QGlyphRun
inline void QQuickTextNodeEngine::addSelectedGlyphs(const QGlyphRun &glyphRun)
{
    int currentSize = m_currentLineTree.size();
    BinaryTreeNode::insert(&m_currentLineTree,
                           glyphRun,
                           Selected,
                           Decoration::NoDecoration,
                           m_underlineStyle,
                           m_textColor,
                           m_backgroundColor,
                           m_decorationColor,
                           m_position);
    m_hasSelection = m_hasSelection || m_currentLineTree.size() > currentSize;
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 540, as _ZN20QQuickTextNodeEngine19addUnselectedGlyphsERK9QGlyphRun
inline void QQuickTextNodeEngine::addUnselectedGlyphs(const QGlyphRun &glyphRun)
{
    BinaryTreeNode::insert(&m_currentLineTree,
                           glyphRun,
                           Unselected,
                           Decoration::NoDecoration,
                           m_underlineStyle,
                           m_textColor,
                           m_backgroundColor,
                           m_decorationColor,
                           m_position);
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 621, as _ZN20QQuickTextNodeEngine16addGlyphsInRangeEiiN15QTextCharFormat14UnderlineStyleERK6QColorS4_S4_ii
inline void QQuickTextNodeEngine::addGlyphsInRange(int rangeStart, int rangeLength,
                                            QTextCharFormat::UnderlineStyle underlineStyle,
                                            const QColor &color, const QColor &backgroundColor, const QColor &decorationColor,
                                            int selectionStart, int selectionEnd)
{
    QColor oldColor;
    if (color.isValid()) {
        oldColor = m_textColor;
        m_textColor = color;
    }

    QColor oldBackgroundColor = m_backgroundColor;
    if (backgroundColor.isValid()) {
        oldBackgroundColor = m_backgroundColor;
        m_backgroundColor = backgroundColor;
    }

    QColor oldDecorationColor = m_decorationColor;
    if (decorationColor.isValid()) {
        oldDecorationColor = m_decorationColor;
        m_decorationColor = decorationColor;
    }

    QTextCharFormat::UnderlineStyle oldUnderlineStyle = m_underlineStyle;
    m_underlineStyle = underlineStyle;

    bool hasSelection = selectionEnd >= 0
            && selectionStart <= selectionEnd;

    QTextLine &line = m_currentLine;
    int rangeEnd = rangeStart + rangeLength;
    if (!hasSelection || (selectionStart > rangeEnd || selectionEnd < rangeStart)) {
        const QList<QGlyphRun> glyphRuns = line.glyphRuns(rangeStart, rangeLength);
        for (const QGlyphRun &glyphRun : glyphRuns)
            addUnselectedGlyphs(glyphRun);
    } else {
        if (rangeStart < selectionStart) {
            int length = qMin(selectionStart - rangeStart, rangeLength);
            const QList<QGlyphRun> glyphRuns = line.glyphRuns(rangeStart, length);
            for (const QGlyphRun &glyphRun : glyphRuns)
                addUnselectedGlyphs(glyphRun);
        }

        if (rangeEnd > selectionStart) {
            int start = qMax(selectionStart, rangeStart);
            int length = qMin(selectionEnd - start + 1, rangeEnd - start);
            const QList<QGlyphRun> glyphRuns = line.glyphRuns(start, length);
            for (const QGlyphRun &glyphRun : glyphRuns)
                addSelectedGlyphs(glyphRun);
        }

        if (selectionEnd >= rangeStart && selectionEnd < rangeEnd) {
            int start = selectionEnd + 1;
            int length = rangeEnd - selectionEnd - 1;
            const QList<QGlyphRun> glyphRuns = line.glyphRuns(start, length);
            for (const QGlyphRun &glyphRun : glyphRuns)
                addUnselectedGlyphs(glyphRun);
        }
    }

    if (decorationColor.isValid())
        m_decorationColor = oldDecorationColor;

    if (backgroundColor.isValid())
        m_backgroundColor = oldBackgroundColor;

    if (oldColor.isValid())
        m_textColor = oldColor;

    m_underlineStyle = oldUnderlineStyle;
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 568, as _ZN20QQuickTextNodeEngine18addGlyphsForRangesERK15QVarLengthArrayIN11QTextLayout11FormatRangeELx256EEiiii
inline void QQuickTextNodeEngine::addGlyphsForRanges(const QVarLengthArray<QTextLayout::FormatRange> &ranges,
                                              int start, int end,
                                              int selectionStart, int selectionEnd)
{
    int currentPosition = start;
    int remainingLength = end - start;
    for (const QTextLayout::FormatRange &range : ranges) {
        if (range.start + range.length > currentPosition
                && range.start < currentPosition + remainingLength) {

            if (range.start > currentPosition) {
                addGlyphsInRange(currentPosition, range.start - currentPosition,
                                 QTextCharFormat::NoUnderline,
                                 QColor(), QColor(), QColor(), selectionStart, selectionEnd);
            }
            int rangeEnd = qMin(range.start + range.length, currentPosition + remainingLength);
            QColor rangeColor;
            if (range.format.hasProperty(QTextFormat::ForegroundBrush))
                rangeColor = range.format.foreground().color();
            else if (range.format.isAnchor())
                rangeColor = m_anchorColor;
            QColor rangeBackgroundColor = range.format.hasProperty(QTextFormat::BackgroundBrush)
                    ? range.format.background().color()
                    : QColor();

            QColor rangeDecorationColor = range.format.hasProperty(QTextFormat::TextUnderlineColor)
                    ? range.format.underlineColor()
                    : QColor();

            QTextCharFormat::UnderlineStyle rangeUnderlineStyle = QTextCharFormat::NoUnderline;
            if (range.format.hasProperty(QTextFormat::TextUnderlineStyle))
                rangeUnderlineStyle = range.format.underlineStyle();

            addGlyphsInRange(range.start, rangeEnd - range.start, rangeUnderlineStyle,
                             rangeColor, rangeBackgroundColor,
                             rangeDecorationColor, selectionStart, selectionEnd);

            currentPosition = range.start + range.length;
            remainingLength = end - currentPosition;

        } else if (range.start > currentPosition + remainingLength || remainingLength <= 0) {
            break;
        }
    }

    if (remainingLength > 0) {
        addGlyphsInRange(currentPosition, remainingLength, QTextCharFormat::NoUnderline,
                         QColor(), QColor(), QColor(),
                         selectionStart, selectionEnd);
    }

}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 220, as _ZN20QQuickTextNodeEngine18processCurrentLineEv
inline void QQuickTextNodeEngine::processCurrentLine()
{
    // No glyphs, do nothing
    if (m_currentLineTree.isEmpty())
        return;

    // 1. Go through current line and get correct decoration position for each node based on
    // neighbouring decorations. Add decoration to global list
    // 2. Create clip nodes for all selected text. Try to merge as many as possible within
    // the line.
    // 3. Add QRects to a list of selection rects.
    // 4. Add all nodes to a global processed list
    QVarLengthArray<int> sortedIndexes; // Indexes in tree sorted by x position
    BinaryTreeNode::inOrder(m_currentLineTree, &sortedIndexes);

    Q_ASSERT(sortedIndexes.size() == m_currentLineTree.size());

    SelectionState currentSelectionState = Unselected;
    QRectF currentRect;

    Decorations currentDecorations = Decoration::NoDecoration;
    qreal underlineOffset = 0.0;
    qreal underlineThickness = 0.0;

    qreal overlineOffset = 0.0;
    qreal overlineThickness = 0.0;

    qreal strikeOutOffset = 0.0;
    qreal strikeOutThickness = 0.0;

    QRectF decorationRect = currentRect;

    QColor lastColor;
    QColor lastBackgroundColor;
    QColor lastDecorationColor;
    QTextCharFormat::UnderlineStyle lastUnderlineStyle = QTextCharFormat::NoUnderline;

    QVarLengthArray<TextDecoration, 16> pendingUnderlines;
    QVarLengthArray<TextDecoration, 16> pendingOverlines;
    QVarLengthArray<TextDecoration, 16> pendingStrikeOuts;
    if (!sortedIndexes.isEmpty()) {
        QQuickDefaultClipNode *currentClipNode = m_hasSelection ? new QQuickDefaultClipNode(QRectF()) : nullptr;
        bool currentClipNodeUsed = false;
        for (int i=0; i<=sortedIndexes.size(); ++i) {
            BinaryTreeNode *node = nullptr;
            if (i < sortedIndexes.size()) {
                int sortedIndex = sortedIndexes.at(i);
                Q_ASSERT(sortedIndex < m_currentLineTree.size());

                node = m_currentLineTree.data() + sortedIndex;
                if (i == 0)
                    currentSelectionState = node->selectionState;
            }

            // Update decorations
            if (currentDecorations != Decoration::NoDecoration) {
                decorationRect.setY(m_position.y() + m_currentLine.y());
                decorationRect.setHeight(m_currentLine.height());

                // Extend decoration rect to the next node only if the next node continues the
                // same decoration, or if it is directly adjacent. Don't extend across gaps
                // (e.g. tab characters) to a node that does not share the same decoration, as
                // that would draw the decoration through invisible content.
                if (node != nullptr) {
                    const bool continuesDecoration = node->decorations & currentDecorations;
                    if (continuesDecoration || node->boundingRect.left() < decorationRect.right())
                        decorationRect.setRight(node->boundingRect.left());
                }

                TextDecoration textDecoration(currentSelectionState, decorationRect, lastColor);
                if (lastDecorationColor.isValid() &&
                        (currentDecorations.testFlag(Decoration::Underline) ||
                         currentDecorations.testFlag(Decoration::Overline) ||
                         currentDecorations.testFlag(Decoration::StrikeOut)))
                    textDecoration.color = lastDecorationColor;

                if (currentDecorations & Decoration::Underline) {
                    textDecoration.underlineStyle = lastUnderlineStyle;
                    // Try to merge with previous underline if style, color, and selection match
                    if (!pendingUnderlines.isEmpty()) {
                        TextDecoration &last = pendingUnderlines.last();
                        // Half-pixel threshold accounts for floating-point gaps between adjacent glyph runs
                        constexpr qreal mergeThreshold = 0.5;
                        if (last.underlineStyle == lastUnderlineStyle
                            && last.color == textDecoration.color
                            && last.selectionState == textDecoration.selectionState
                            && qAbs(last.rect.right() - textDecoration.rect.left()) < mergeThreshold) {
                            // Extend previous range instead of creating a new one
                            last.rect.setRight(textDecoration.rect.right());
                        } else {
                            pendingUnderlines.append(textDecoration);
                        }
                    } else {
                        pendingUnderlines.append(textDecoration);
                    }
                }

                if (currentDecorations & Decoration::Overline)
                    pendingOverlines.append(textDecoration);

                if (currentDecorations & Decoration::StrikeOut)
                    pendingStrikeOuts.append(textDecoration);

                if (currentDecorations & Decoration::Background)
                    m_backgrounds.append(std::make_pair(decorationRect, lastBackgroundColor));
            }

            // If we've reached an unselected node from a selected node, we add the
            // selection rect to the graph, and we add decoration every time the
            // selection state changes, because that means the text color changes
            if (node == nullptr || node->selectionState != currentSelectionState) {
                currentRect.setY(m_position.y() + m_currentLine.y());
                currentRect.setHeight(m_currentLine.height());

                if (currentSelectionState == Selected)
                    m_selectionRects.append(currentRect);

                if (currentClipNode != nullptr) {
                    if (!currentClipNodeUsed) {
                        delete currentClipNode;
                    } else {
                        currentClipNode->setIsRectangular(true);
                        currentClipNode->setRect(currentRect);
                        currentClipNode->update();
                    }
                }

                if (node != nullptr && m_hasSelection)
                    currentClipNode = new QQuickDefaultClipNode(QRectF());
                else
                    currentClipNode = nullptr;
                currentClipNodeUsed = false;

                if (node != nullptr) {
                    currentSelectionState = node->selectionState;
                    currentRect = node->boundingRect;

                    // Make sure currentRect is valid, otherwise the unite won't work
                    if (currentRect.isNull())
                        currentRect.setSize(QSizeF(1, 1));
                }
            } else {
                if (currentRect.isNull())
                    currentRect = node->boundingRect;
                else
                    currentRect = currentRect.united(node->boundingRect);
            }

            if (node != nullptr) {
                if (node->selectionState == Selected) {
                    node->clipNode = currentClipNode;
                    currentClipNodeUsed = true;
                }

                decorationRect = node->boundingRect;

                // If previous item(s) had underline and current does not, then we add the
                // pending lines to the lists and likewise for overlines and strikeouts
                if (!pendingUnderlines.isEmpty()
                        && !(node->decorations & Decoration::Underline)) {
                    addTextDecorations(pendingUnderlines, underlineOffset, underlineThickness);

                    pendingUnderlines.clear();

                    underlineOffset = 0.0;
                    underlineThickness = 0.0;
                }

                // ### Add pending when overlineOffset/thickness changes to minimize number of
                // nodes
                if (!pendingOverlines.isEmpty()) {
                    addTextDecorations(pendingOverlines, overlineOffset, overlineThickness);

                    pendingOverlines.clear();

                    overlineOffset = 0.0;
                    overlineThickness = 0.0;
                }

                // ### Add pending when overlineOffset/thickness changes to minimize number of
                // nodes
                if (!pendingStrikeOuts.isEmpty()) {
                    addTextDecorations(pendingStrikeOuts, strikeOutOffset, strikeOutThickness);

                    pendingStrikeOuts.clear();

                    strikeOutOffset = 0.0;
                    strikeOutThickness = 0.0;
                }

                // Merge current values with previous. Prefer greatest thickness
                QRawFont rawFont = node->glyphRun.rawFont();
                if (node->decorations & Decoration::Underline) {
                    if (rawFont.lineThickness() > underlineThickness) {
                        underlineThickness = rawFont.lineThickness();
                        underlineOffset = rawFont.underlinePosition();
                    }
                }

                if (node->decorations & Decoration::Overline) {
                    overlineOffset = -rawFont.ascent();
                    overlineThickness = rawFont.lineThickness();
                }

                if (node->decorations & Decoration::StrikeOut) {
                    strikeOutThickness = rawFont.lineThickness();
                    strikeOutOffset = rawFont.ascent() / -3.0;
                }

                currentDecorations = node->decorations;
                lastColor = node->color;
                lastBackgroundColor = node->backgroundColor;
                lastDecorationColor = node->decorationColor;
                lastUnderlineStyle = node->underlineStyle;
                m_processedNodes.append(*node);
            }
        }

        if (!pendingUnderlines.isEmpty())
            addTextDecorations(pendingUnderlines, underlineOffset, underlineThickness);

        if (!pendingOverlines.isEmpty())
            addTextDecorations(pendingOverlines, overlineOffset, overlineThickness);

        if (!pendingStrikeOuts.isEmpty())
            addTextDecorations(pendingStrikeOuts, strikeOutOffset, strikeOutThickness);
    }

    m_currentLineTree.clear();
    m_currentLine = QTextLine();
    m_hasSelection = false;
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 208, as _ZN20QQuickTextNodeEngine18addTextDecorationsE5QSpanIKNS_14TextDecorationELm18446744073709551615EEdd
inline void QQuickTextNodeEngine::addTextDecorations(QSpan<const TextDecoration> textDecorations,
                                              qreal offset, qreal thickness)
{
    for (auto textDecoration : textDecorations) {
        QRectF &rect = textDecoration.rect;
        rect.setY(qRound(rect.y() + m_currentLine.ascent() + offset));
        rect.setHeight(thickness);

        m_lines.append(textDecoration);
    }
}

//  from ../qtdeclarative/src/quick/items/qquicktextnodeengine.cpp, line 970, as _ZN20QQuickTextNodeEngine12mergeFormatsEP11QTextLayoutP15QVarLengthArrayINS0_11FormatRangeELx256EE
inline void QQuickTextNodeEngine::mergeFormats(QTextLayout *textLayout, QVarLengthArray<QTextLayout::FormatRange> *mergedFormats)
{
    Q_ASSERT(mergedFormats != nullptr);
    if (textLayout == nullptr)
        return;

    const QList<QTextLayout::FormatRange> additionalFormats = textLayout->formats();
    for (QTextLayout::FormatRange additionalFormat : additionalFormats) {
        if (additionalFormat.format.hasProperty(QTextFormat::ForegroundBrush)
         || additionalFormat.format.hasProperty(QTextFormat::BackgroundBrush)
         || additionalFormat.format.hasProperty(QTextFormat::TextUnderlineStyle)
         || additionalFormat.format.hasProperty(QTextFormat::TextUnderlineColor)
         || additionalFormat.format.isAnchor()) {
            // Merge overlapping formats
            if (!mergedFormats->isEmpty()) {
                QTextLayout::FormatRange *lastFormat = mergedFormats->data() + mergedFormats->size() - 1;

                if (additionalFormat.start < lastFormat->start + lastFormat->length) {
                    QTextLayout::FormatRange *mergedRange = nullptr;

                    int length = additionalFormat.length;
                    if (additionalFormat.start > lastFormat->start) {
                        lastFormat->length = additionalFormat.start - lastFormat->start;
                        length -= lastFormat->length;

                        mergedFormats->append(QTextLayout::FormatRange());
                        mergedRange = mergedFormats->data() + mergedFormats->size() - 1;
                        lastFormat = mergedFormats->data() + mergedFormats->size() - 2;
                    } else {
                        mergedRange = lastFormat;
                    }

                    mergedRange->format = lastFormat->format;
                    mergedRange->format.merge(additionalFormat.format);
                    mergedRange->start = additionalFormat.start;

                    int end = qMin(additionalFormat.start + additionalFormat.length,
                                   lastFormat->start + lastFormat->length);

                    mergedRange->length = end - mergedRange->start;
                    length -= mergedRange->length;

                    additionalFormat.start = end;
                    additionalFormat.length = length;
                }
            }

            if (additionalFormat.length > 0)
                mergedFormats->append(additionalFormat);
        }
    }
}
//  -----------------------------------------------------------------------

//  QQuickTextNodeEngine::QQuickTextNodeEngine()
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine *ritual_ZN20QQuickTextNodeEngineC1Ev() {
  return new QQuickTextNodeEngine();
}

//  bool QQuickTextNodeEngine::hasContents() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickTextNodeEngine11hasContentsEv(
    const QQuickTextNodeEngine *self) {
  return self->hasContents();
}

//  void QQuickTextNodeEngine::addTextBlock(QTextDocument *a0, const
//      QTextBlock &a1, const QPointF &position, const QColor &textColor,
//      const QColor &anchorColor, int selectionStart, int selectionEnd,
//      const QRectF &viewport)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine12addTextBlockEP13QTextDocumentRK10QTextBlockRK7QPointFRK6QColorSA_iiRK6QRectF(
    QQuickTextNodeEngine *self,
    QTextDocument *a0,
    const QTextBlock *a1,
    const QPointF *position,
    const QColor *textColor,
    const QColor *anchorColor,
    int selectionStart,
    int selectionEnd,
    const QRectF *viewport) {
  self->addTextBlock(
      a0,
      *a1,
      *position,
      *textColor,
      *anchorColor,
      selectionStart,
      selectionEnd,
      *viewport);
}

//  QTextLine QQuickTextNodeEngine::currentLine() const
extern "C" Q_DECL_EXPORT
QTextLine *ritual_ZNK20QQuickTextNodeEngine11currentLineEv(
    const QQuickTextNodeEngine *self) {
  return new QTextLine(self->currentLine());
}

//  void QQuickTextNodeEngine::setCurrentLine(const QTextLine &currentLine)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine14setCurrentLineERK9QTextLine(
    QQuickTextNodeEngine *self,
    const QTextLine *currentLine) {
  self->setCurrentLine(*currentLine);
}

//  void QQuickTextNodeEngine::setCurrentTextDirection(Qt::LayoutDirection
//      textDirection)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine23setCurrentTextDirectionEN2Qt15LayoutDirectionE(
    QQuickTextNodeEngine *self,
    Qt::LayoutDirection textDirection) {
  self->setCurrentTextDirection(textDirection);
}

//  void QQuickTextNodeEngine::addBorder(const QRectF &rect, qreal border,
//      QTextFrameFormat::BorderStyle borderStyle, const QBrush &borderBrush)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine9addBorderERK6QRectFdN16QTextFrameFormat11BorderStyleERK6QBrush(
    QQuickTextNodeEngine *self,
    const QRectF *rect,
    qreal border,
    QTextFrameFormat::BorderStyle borderStyle,
    const QBrush *borderBrush) {
  self->addBorder(*rect, border, borderStyle, *borderBrush);
}

//  void QQuickTextNodeEngine::addFrameDecorations(QTextDocument *document,
//      QTextFrame *frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine19addFrameDecorationsEP13QTextDocumentP10QTextFrame(
    QQuickTextNodeEngine *self,
    QTextDocument *document,
    QTextFrame *frame) {
  self->addFrameDecorations(document, frame);
}

//  void QQuickTextNodeEngine::addImage(const QRectF &rect, const QImage
//      &image, qreal ascent, SelectionState selectionState,
//      QTextFrameFormat::Position layoutPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine8addImageERK6QRectFRK6QImagedNS_14SelectionStateEN16QTextFrameFormat8PositionE(
    QQuickTextNodeEngine *self,
    const QRectF *rect,
    const QImage *image,
    qreal ascent,
    QQuickTextNodeEngine::SelectionState selectionState,
    QTextFrameFormat::Position layoutPosition) {
  self->addImage(*rect, *image, ascent, selectionState, layoutPosition);
}

//  int QQuickTextNodeEngine::addText(const QTextBlock &block, const
//      QTextCharFormat &charFormat, const QColor &textColor, const
//      QVarLengthArray<QTextLayout::FormatRange> &colorChanges, int textPos,
//      int fragmentEnd, int selectionStart, int selectionEnd)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickTextNodeEngine7addTextERK10QTextBlockRK15QTextCharFormatRK6QColorRK15QVarLengthArrayIN11QTextLayout11FormatRangeELx256EEiiii(
    QQuickTextNodeEngine *self,
    const QTextBlock *block,
    const QTextCharFormat *charFormat,
    const QColor *textColor,
    const QVarLengthArray<QTextLayout::FormatRange> *colorChanges,
    int textPos,
    int fragmentEnd,
    int selectionStart,
    int selectionEnd) {
  return self->addText(
      *block,
      *charFormat,
      *textColor,
      *colorChanges,
      textPos,
      fragmentEnd,
      selectionStart,
      selectionEnd);
}

//  void QQuickTextNodeEngine::addTextObject(const QTextBlock &block, const
//      QPointF &position, const QTextCharFormat &format, SelectionState
//      selectionState, QTextDocument *textDocument, int pos,
//      QTextFrameFormat::Position layoutPosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine13addTextObjectERK10QTextBlockRK7QPointFRK15QTextCharFormatNS_14SelectionStateEP13QTextDocumentiN16QTextFrameFormat8PositionE(
    QQuickTextNodeEngine *self,
    const QTextBlock *block,
    const QPointF *position,
    const QTextCharFormat *format,
    QQuickTextNodeEngine::SelectionState selectionState,
    QTextDocument *textDocument,
    int pos,
    QTextFrameFormat::Position layoutPosition) {
  self->addTextObject(
      *block,
      *position,
      *format,
      selectionState,
      textDocument,
      pos,
      layoutPosition);
}

//  void QQuickTextNodeEngine::addSelectedGlyphs(const QGlyphRun &glyphRun)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine17addSelectedGlyphsERK9QGlyphRun(
    QQuickTextNodeEngine *self,
    const QGlyphRun *glyphRun) {
  self->addSelectedGlyphs(*glyphRun);
}

//  void QQuickTextNodeEngine::addUnselectedGlyphs(const QGlyphRun &glyphRun)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine19addUnselectedGlyphsERK9QGlyphRun(
    QQuickTextNodeEngine *self,
    const QGlyphRun *glyphRun) {
  self->addUnselectedGlyphs(*glyphRun);
}

//  void QQuickTextNodeEngine::addGlyphsInRange(int rangeStart, int rangeEnd,
//      QTextCharFormat::UnderlineStyle underlineStyle, const QColor &color,
//      const QColor &backgroundColor, const QColor &underlineColor, int
//      selectionStart, int selectionEnd)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine16addGlyphsInRangeEiiN15QTextCharFormat14UnderlineStyleERK6QColorS4_S4_ii(
    QQuickTextNodeEngine *self,
    int rangeStart,
    int rangeEnd,
    QTextCharFormat::UnderlineStyle underlineStyle,
    const QColor *color,
    const QColor *backgroundColor,
    const QColor *underlineColor,
    int selectionStart,
    int selectionEnd) {
  self->addGlyphsInRange(
      rangeStart,
      rangeEnd,
      underlineStyle,
      *color,
      *backgroundColor,
      *underlineColor,
      selectionStart,
      selectionEnd);
}

//  void QQuickTextNodeEngine::addGlyphsForRanges(const
//      QVarLengthArray<QTextLayout::FormatRange> &ranges, int start, int
//      end, int selectionStart, int selectionEnd)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine18addGlyphsForRangesERK15QVarLengthArrayIN11QTextLayout11FormatRangeELx256EEiiii(
    QQuickTextNodeEngine *self,
    const QVarLengthArray<QTextLayout::FormatRange> *ranges,
    int start,
    int end,
    int selectionStart,
    int selectionEnd) {
  self->addGlyphsForRanges(
      *ranges,
      start,
      end,
      selectionStart,
      selectionEnd);
}

//  void QQuickTextNodeEngine::setSelectionColor(const QColor
//      &selectionColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine17setSelectionColorERK6QColor(
    QQuickTextNodeEngine *self,
    const QColor *selectionColor) {
  self->setSelectionColor(*selectionColor);
}

//  void QQuickTextNodeEngine::setSelectedTextColor(const QColor
//      &selectedTextColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine20setSelectedTextColorERK6QColor(
    QQuickTextNodeEngine *self,
    const QColor *selectedTextColor) {
  self->setSelectedTextColor(*selectedTextColor);
}

//  void QQuickTextNodeEngine::setTextColor(const QColor &textColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine12setTextColorERK6QColor(
    QQuickTextNodeEngine *self,
    const QColor *textColor) {
  self->setTextColor(*textColor);
}

//  void QQuickTextNodeEngine::setAnchorColor(const QColor &anchorColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine14setAnchorColorERK6QColor(
    QQuickTextNodeEngine *self,
    const QColor *anchorColor) {
  self->setAnchorColor(*anchorColor);
}

//  void QQuickTextNodeEngine::setPosition(const QPointF &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine11setPositionERK7QPointF(
    QQuickTextNodeEngine *self,
    const QPointF *position) {
  self->setPosition(*position);
}

//  void QQuickTextNodeEngine::setDevicePixelRatio(qreal dpr)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine19setDevicePixelRatioEd(
    QQuickTextNodeEngine *self,
    qreal dpr) {
  self->setDevicePixelRatio(dpr);
}

//  void QQuickTextNodeEngine::processCurrentLine()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine18processCurrentLineEv(
    QQuickTextNodeEngine *self) {
  self->processCurrentLine();
}

//  void QQuickTextNodeEngine::addTextDecorations(QSpan<const TextDecoration>
//      textDecorations, qreal offset, qreal thickness)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine18addTextDecorationsE5QSpanIKNS_14TextDecorationELm18446744073709551615EEdd(
    QQuickTextNodeEngine *self,
    const QSpan<const QQuickTextNodeEngine::TextDecoration> *textDecorations,
    qreal offset,
    qreal thickness) {
  self->addTextDecorations(*textDecorations, offset, thickness);
}

//  void QQuickTextNodeEngine::mergeFormats(QTextLayout *textLayout,
//      QVarLengthArray<QTextLayout::FormatRange> *mergedFormats)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngine12mergeFormatsEP11QTextLayoutP15QVarLengthArrayINS0_11FormatRangeELx256EE(
    QQuickTextNodeEngine *self,
    QTextLayout *textLayout,
    QVarLengthArray<QTextLayout::FormatRange> *mergedFormats) {
  self->mergeFormats(textLayout, mergedFormats);
}

//  QQuickTextNodeEngine::~QQuickTextNodeEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickTextNodeEngineD1Ev(QQuickTextNodeEngine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQuickTextNodeEngine::QQuickTextNodeEngine(const QQuickTextNodeEngine
//      &other)
extern "C" Q_DECL_EXPORT
QQuickTextNodeEngine *ritual_ZN20QQuickTextNodeEngineC1ERKS_(
    const QQuickTextNodeEngine *other) {
  return new QQuickTextNodeEngine(*other);
}

//  reads the data member QColor QQuickTextNodeEngine::m_selectionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QQuickTextNodeEngine16m_selectionColor(
    QQuickTextNodeEngine *self) {
  return &self->m_selectionColor;
}

//  writes the data member QColor QQuickTextNodeEngine::m_selectionColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine16m_selectionColor(
    QQuickTextNodeEngine *self,
    const QColor *value) {
  self->m_selectionColor = *value;
}

//  reads the data member QColor QQuickTextNodeEngine::m_textColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QQuickTextNodeEngine11m_textColor(
    QQuickTextNodeEngine *self) {
  return &self->m_textColor;
}

//  writes the data member QColor QQuickTextNodeEngine::m_textColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine11m_textColor(
    QQuickTextNodeEngine *self,
    const QColor *value) {
  self->m_textColor = *value;
}

//  reads the data member QColor QQuickTextNodeEngine::m_backgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QQuickTextNodeEngine17m_backgroundColor(
    QQuickTextNodeEngine *self) {
  return &self->m_backgroundColor;
}

//  writes the data member QColor QQuickTextNodeEngine::m_backgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine17m_backgroundColor(
    QQuickTextNodeEngine *self,
    const QColor *value) {
  self->m_backgroundColor = *value;
}

//  reads the data member QColor QQuickTextNodeEngine::m_decorationColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QQuickTextNodeEngine17m_decorationColor(
    QQuickTextNodeEngine *self) {
  return &self->m_decorationColor;
}

//  writes the data member QColor QQuickTextNodeEngine::m_decorationColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine17m_decorationColor(
    QQuickTextNodeEngine *self,
    const QColor *value) {
  self->m_decorationColor = *value;
}

//  reads the data member QColor QQuickTextNodeEngine::m_selectedTextColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QQuickTextNodeEngine19m_selectedTextColor(
    QQuickTextNodeEngine *self) {
  return &self->m_selectedTextColor;
}

//  writes the data member QColor QQuickTextNodeEngine::m_selectedTextColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine19m_selectedTextColor(
    QQuickTextNodeEngine *self,
    const QColor *value) {
  self->m_selectedTextColor = *value;
}

//  reads the data member QColor QQuickTextNodeEngine::m_anchorColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QQuickTextNodeEngine13m_anchorColor(
    QQuickTextNodeEngine *self) {
  return &self->m_anchorColor;
}

//  writes the data member QColor QQuickTextNodeEngine::m_anchorColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine13m_anchorColor(
    QQuickTextNodeEngine *self,
    const QColor *value) {
  self->m_anchorColor = *value;
}

//  reads the data member QPointF QQuickTextNodeEngine::m_position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_20QQuickTextNodeEngine10m_position(
    QQuickTextNodeEngine *self) {
  return &self->m_position;
}

//  writes the data member QPointF QQuickTextNodeEngine::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine10m_position(
    QQuickTextNodeEngine *self,
    const QPointF *value) {
  self->m_position = *value;
}

//  reads the data member QTextCharFormat::UnderlineStyle
//      QQuickTextNodeEngine::m_underlineStyle
extern "C" Q_DECL_EXPORT
QTextCharFormat::UnderlineStyle ritual_get_20QQuickTextNodeEngine16m_underlineStyle(
    QQuickTextNodeEngine *self) {
  return self->m_underlineStyle;
}

//  writes the data member QTextCharFormat::UnderlineStyle
//      QQuickTextNodeEngine::m_underlineStyle
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine16m_underlineStyle(
    QQuickTextNodeEngine *self,
    QTextCharFormat::UnderlineStyle value) {
  self->m_underlineStyle = value;
}

//  reads the data member QTextLine QQuickTextNodeEngine::m_currentLine
extern "C" Q_DECL_EXPORT
QTextLine *ritual_get_20QQuickTextNodeEngine13m_currentLine(
    QQuickTextNodeEngine *self) {
  return &self->m_currentLine;
}

//  writes the data member QTextLine QQuickTextNodeEngine::m_currentLine
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine13m_currentLine(
    QQuickTextNodeEngine *self,
    const QTextLine *value) {
  self->m_currentLine = *value;
}

//  reads the data member Qt::LayoutDirection
//      QQuickTextNodeEngine::m_currentTextDirection
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_get_20QQuickTextNodeEngine22m_currentTextDirection(
    QQuickTextNodeEngine *self) {
  return self->m_currentTextDirection;
}

//  writes the data member Qt::LayoutDirection
//      QQuickTextNodeEngine::m_currentTextDirection
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine22m_currentTextDirection(
    QQuickTextNodeEngine *self,
    Qt::LayoutDirection value) {
  self->m_currentTextDirection = value;
}

//  reads the data member QList<QRectF>
//      QQuickTextNodeEngine::m_selectionRects
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_get_20QQuickTextNodeEngine16m_selectionRects(
    QQuickTextNodeEngine *self) {
  return &self->m_selectionRects;
}

//  writes the data member QList<QRectF>
//      QQuickTextNodeEngine::m_selectionRects
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine16m_selectionRects(
    QQuickTextNodeEngine *self,
    const QList<QRectF> *value) {
  self->m_selectionRects = *value;
}

//  reads the data member QList<BinaryTreeNode>
//      QQuickTextNodeEngine::m_processedNodes
extern "C" Q_DECL_EXPORT
QList<QQuickTextNodeEngine::BinaryTreeNode> *ritual_get_20QQuickTextNodeEngine16m_processedNodes(
    QQuickTextNodeEngine *self) {
  return &self->m_processedNodes;
}

//  writes the data member QList<BinaryTreeNode>
//      QQuickTextNodeEngine::m_processedNodes
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine16m_processedNodes(
    QQuickTextNodeEngine *self,
    const QList<QQuickTextNodeEngine::BinaryTreeNode> *value) {
  self->m_processedNodes = *value;
}

//  reads the data member qreal QQuickTextNodeEngine::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QQuickTextNodeEngine18m_devicePixelRatio(
    QQuickTextNodeEngine *self) {
  return self->m_devicePixelRatio;
}

//  writes the data member qreal QQuickTextNodeEngine::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine18m_devicePixelRatio(
    QQuickTextNodeEngine *self,
    qreal value) {
  self->m_devicePixelRatio = value;
}

//  reads the data member bool QQuickTextNodeEngine::m_hasSelection
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuickTextNodeEngine14m_hasSelection(
    QQuickTextNodeEngine *self) {
  return self->m_hasSelection;
}

//  writes the data member bool QQuickTextNodeEngine::m_hasSelection
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine14m_hasSelection(
    QQuickTextNodeEngine *self,
    bool value) {
  self->m_hasSelection = value;
}

//  reads the data member bool QQuickTextNodeEngine::m_hasContents
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuickTextNodeEngine13m_hasContents(
    QQuickTextNodeEngine *self) {
  return self->m_hasContents;
}

//  writes the data member bool QQuickTextNodeEngine::m_hasContents
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine13m_hasContents(
    QQuickTextNodeEngine *self,
    bool value) {
  self->m_hasContents = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QList<TextDecoration> QQuickTextNodeEngine::m_lines
extern "C" Q_DECL_EXPORT
QList<QQuickTextNodeEngine::TextDecoration> *ritual_get_20QQuickTextNodeEngine7m_lines(
    QQuickTextNodeEngine *self) {
  return &self->m_lines;
}

//  writes the data member QList<TextDecoration>
//      QQuickTextNodeEngine::m_lines
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickTextNodeEngine7m_lines(
    QQuickTextNodeEngine *self,
    const QList<QQuickTextNodeEngine::TextDecoration> *value) {
  self->m_lines = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextNodeEngine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextNodeEngine() {
  return new QMetaType(QMetaType::fromType<QQuickTextNodeEngine>());
}
