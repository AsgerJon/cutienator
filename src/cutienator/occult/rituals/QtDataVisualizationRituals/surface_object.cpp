//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/surfaceobject_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/surfaceobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/surfaceobject_p.h>
#include <QtDataVisualization/private/surface3drenderer_p.h>
#include <QtGui/QVector2D>
#include <QtDataVisualization/private/abstractobjecthelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 861, as _ZN13SurfaceObject5uvBufEv
inline GLuint SurfaceObject::uvBuf()
{
    if (!m_meshDataLoaded)
        qFatal("No loaded object");

    if (m_returnTextureBuffer)
        return m_uvTextureBuffer;
    else
        return m_uvbuffer;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 25, as _ZN13SurfaceObjectD2Ev
inline SurfaceObject::~SurfaceObject()
{
    if (QOpenGLContext::currentContext()) {
        glDeleteBuffers(1, &m_gridElementbuffer);
        glDeleteBuffers(1, &m_uvTextureBuffer);
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/abstractobjecthelper.cpp, line 8, as _ZN20AbstractObjectHelperC2Ev
inline AbstractObjectHelper::AbstractObjectHelper()
    : m_vertexbuffer(0),
      m_normalbuffer(0),
      m_uvbuffer(0),
      m_elementbuffer(0),
      m_indexCount(0),
      m_meshDataLoaded(false)
{
    initializeOpenGLFunctions();
}

//  from ../qtdatavis3d/src/datavisualization/utils/abstractobjecthelper.cpp, line 19, as _ZN20AbstractObjectHelperD2Ev
inline AbstractObjectHelper::~AbstractObjectHelper()
{
    if (QOpenGLContext::currentContext()) {
        glDeleteBuffers(1, &m_vertexbuffer);
        glDeleteBuffers(1, &m_uvbuffer);
        glDeleteBuffers(1, &m_normalbuffer);
        glDeleteBuffers(1, &m_elementbuffer);
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/abstractobjecthelper.cpp, line 43, as _ZN20AbstractObjectHelper5uvBufEv
inline GLuint AbstractObjectHelper::uvBuf()
{
    if (!m_meshDataLoaded)
        qFatal("No loaded object");
    return m_uvbuffer;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 11, as _ZN13SurfaceObjectC1EP17Surface3DRenderer
inline SurfaceObject::SurfaceObject(Surface3DRenderer *renderer)
    : m_axisCacheX(renderer->m_axisCacheX),
      m_axisCacheY(renderer->m_axisCacheY),
      m_axisCacheZ(renderer->m_axisCacheZ),
      m_renderer(renderer)
{
    glGenBuffers(1, &m_vertexbuffer);
    glGenBuffers(1, &m_normalbuffer);
    glGenBuffers(1, &m_uvbuffer);
    glGenBuffers(1, &m_elementbuffer);
    glGenBuffers(1, &m_gridElementbuffer);
    glGenBuffers(1, &m_uvTextureBuffer);
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 277, as _ZN13SurfaceObject9smoothUVsERK5QListIPS0_I16QSurfaceDataItemEES6_
inline void SurfaceObject::smoothUVs(const QSurfaceDataArray &dataArray,
                              const QSurfaceDataArray &modelArray)
{
    if (dataArray.size() == 0 || modelArray.size() == 0)
        return;

    int columns = dataArray.at(0)->size();
    int rows = dataArray.size();
    float xRangeNormalizer = dataArray.at(0)->at(columns - 1).x() - dataArray.at(0)->at(0).x();
    float zRangeNormalizer = dataArray.at(rows - 1)->at(0).z() - dataArray.at(0)->at(0).z();
    float xMin = dataArray.at(0)->at(0).x();
    float zMin = dataArray.at(0)->at(0).z();
    const bool zDescending = m_dataDimension.testFlag(SurfaceObject::ZDescending);
    const bool xDescending = m_dataDimension.testFlag(SurfaceObject::XDescending);

    QList<QVector2D> uvs;
    uvs.resize(m_rows * m_columns);
    int index = 0;
    for (int i = 0; i < m_rows; i++) {
        float y = (modelArray.at(i)->at(0).z() - zMin) / zRangeNormalizer;
        if (zDescending)
            y = 1.0f - y;
        const QSurfaceDataRow &p = *modelArray.at(i);
        for (int j = 0; j < m_columns; j++) {
            float x = (p.at(j).x() - xMin) / xRangeNormalizer;
            if (xDescending)
                x = 1.0f - x;
            uvs[index] = QVector2D(x, y);
            index++;
        }
    }

    if (uvs.size() > 0) {
        glBindBuffer(GL_ARRAY_BUFFER, m_uvTextureBuffer);
        glBufferData(GL_ARRAY_BUFFER, uvs.size() * sizeof(QVector2D),
                     &uvs.at(0), GL_STATIC_DRAW);
        glBindBuffer(GL_ARRAY_BUFFER, 0);

        m_returnTextureBuffer = true;
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 582, as _ZN13SurfaceObject9coarseUVsERK5QListIPS0_I16QSurfaceDataItemEES6_
inline void SurfaceObject::coarseUVs(const QSurfaceDataArray &dataArray,
                              const QSurfaceDataArray &modelArray)
{
    if (dataArray.size() == 0 || modelArray.size() == 0)
        return;

    int columns = dataArray.at(0)->size();
    int rows = dataArray.size();
    float xRangeNormalizer = dataArray.at(0)->at(columns - 1).x() - dataArray.at(0)->at(0).x();
    float zRangeNormalizer = dataArray.at(rows - 1)->at(0).z() - dataArray.at(0)->at(0).z();
    float xMin = dataArray.at(0)->at(0).x();
    float zMin = dataArray.at(0)->at(0).z();
    const bool zDescending = m_dataDimension.testFlag(SurfaceObject::ZDescending);
    const bool xDescending = m_dataDimension.testFlag(SurfaceObject::XDescending);

    QList<QVector2D> uvs;
    uvs.resize(m_rows * m_columns * 2);
    int index = 0;
    int colLimit = m_columns - 1;
    for (int i = 0; i < m_rows; i++) {
        float y = (modelArray.at(i)->at(0).z() - zMin) / zRangeNormalizer;
        if (zDescending)
            y = 1.0f - y;
        const QSurfaceDataRow &p = *modelArray.at(i);
        for (int j = 0; j < m_columns; j++) {
            float x = (p.at(j).x() - xMin) / xRangeNormalizer;
            if (xDescending)
                x = 1.0f - x;
            uvs[index] = QVector2D(x, y);
            index++;
            if (j > 0 && j < colLimit) {
                uvs[index] = uvs[index - 1];
                index++;
            }
        }
    }

    if (uvs.size() > 0) {
        glBindBuffer(GL_ARRAY_BUFFER, m_uvTextureBuffer);
        glBufferData(GL_ARRAY_BUFFER, uvs.size() * sizeof(QVector2D),
                     &uvs.at(0), GL_STATIC_DRAW);
        glBindBuffer(GL_ARRAY_BUFFER, 0);

        m_returnTextureBuffer = true;
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 391, as _ZN13SurfaceObject19createSmoothIndicesEiiii
inline void SurfaceObject::createSmoothIndices(int x, int y, int endX, int endY)
{
    if (endX >= m_columns)
        endX = m_columns - 1;
    if (endY >= m_rows)
        endY = m_rows - 1;
    if (x > endX)
        x = endX - 1;
    if (y > endY)
        y = endY - 1;

    m_indexCount = 6 * (endX - x) * (endY - y);
    GLint *indices = new GLint[m_indexCount];
    int p = 0;
    int rowEnd = endY * m_columns;
    for (int row = y * m_columns; row < rowEnd; row += m_columns) {
        for (int j = x; j < endX; j++) {
            if ((m_dataDimension == BothAscending) || (m_dataDimension == BothDescending)) {
                // Left triangle
                indices[p++] = row + j + 1;
                indices[p++] = row + m_columns + j;
                indices[p++] = row + j;

                // Right triangle
                indices[p++] = row + m_columns + j + 1;
                indices[p++] = row + m_columns + j;
                indices[p++] = row + j + 1;
            } else if (m_dataDimension == XDescending) {
                // Right triangle
                indices[p++] = row + m_columns + j;
                indices[p++] = row + m_columns + j + 1;
                indices[p++] = row + j;

                // Left triangle
                indices[p++] = row + j;
                indices[p++] = row + m_columns + j + 1;
                indices[p++] = row + j + 1;
            } else {
                // Left triangle
                indices[p++] = row + m_columns + j;
                indices[p++] = row + m_columns + j + 1;
                indices[p++] = row + j;

                // Right triangle
                indices[p++] = row + j;
                indices[p++] = row + m_columns + j + 1;
                indices[p++] = row + j + 1;

            }
        }
    }

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, m_elementbuffer);
    glBufferData(GL_ELEMENT_ARRAY_BUFFER, m_indexCount * sizeof(GLint),
                 indices, GL_STATIC_DRAW);

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0);

    delete[] indices;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 693, as _ZN13SurfaceObject22createCoarseSubSectionEiiii
inline void SurfaceObject::createCoarseSubSection(int x, int y, int columns, int rows)
{
    if (columns > m_columns)
        columns = m_columns;
    if (rows > m_rows)
        rows = m_rows;
    if (x > columns)
        x = columns - 1;
    if (y > rows)
        y = rows - 1;

    int rowLimit = rows - 1;
    int doubleColumns = m_columns * 2 - 2;
    int doubleColumnsLimit = columns * 2 - 2;
    int rowColLimit = rowLimit * doubleColumns;
    m_indexCount = 6 * (columns - 1 - x) * (rowLimit - y);

    int p = 0;
    GLint *indices = new GLint[m_indexCount];
    for (int row = y * doubleColumns, upperRow = (y + 1) * doubleColumns;
         row < rowColLimit;
         row += doubleColumns, upperRow += doubleColumns) {
        for (int j = 2 * x; j < doubleColumnsLimit; j += 2)
            createCoarseIndices(indices, p, row, upperRow, j);
    }

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, m_elementbuffer);
    glBufferData(GL_ELEMENT_ARRAY_BUFFER, m_indexCount * sizeof(GLint),
                 indices, GL_STATIC_DRAW);

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0);

    delete[] indices;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 452, as _ZN13SurfaceObject27createSmoothGridlineIndicesEiiii
inline void SurfaceObject::createSmoothGridlineIndices(int x, int y, int endX, int endY)
{
    if (endX >= m_columns)
        endX = m_columns - 1;
    if (endY >= m_rows)
        endY = m_rows - 1;
    if (x > endX)
        x = endX - 1;
    if (y > endY)
        y = endY - 1;

    int nColumns = endX - x + 1;
    int nRows = endY - y + 1;
    m_gridIndexCount = 2 * nColumns * (nRows - 1) + 2 * nRows * (nColumns - 1);
    GLint *gridIndices = new GLint[m_gridIndexCount];
    int p = 0;
    for (int i = y, row = m_columns * y; i <= endY; i++, row += m_columns) {
        for (int j = x; j < endX; j++) {
            gridIndices[p++] = row + j;
            gridIndices[p++] = row + j + 1;
        }
    }
    for (int i = y, row = m_columns * y; i < endY; i++, row += m_columns) {
        for (int j = x; j <= endX; j++) {
            gridIndices[p++] = row + j;
            gridIndices[p++] = row + j + m_columns;
        }
    }

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, m_gridElementbuffer);
    glBufferData(GL_ELEMENT_ARRAY_BUFFER, m_gridIndexCount * sizeof(GLint),
                 gridIndices, GL_STATIC_DRAW);

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0);

    delete[] gridIndices;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 728, as _ZN13SurfaceObject27createCoarseGridlineIndicesEiiii
inline void SurfaceObject::createCoarseGridlineIndices(int x, int y, int endX, int endY)
{
    if (endX >= m_columns)
        endX = m_columns - 1;
    if (endY >= m_rows)
        endY = m_rows - 1;
    if (x > endX)
        x = endX - 1;
    if (y > endY)
        y = endY - 1;

    int nColumns = endX - x + 1;
    int nRows = endY - y + 1;
    int doubleEndX = endX * 2;
    int doubleColumns = m_columns * 2 - 2;
    int rowColLimit = endY * doubleColumns;

    m_gridIndexCount = 2 * nColumns * (nRows - 1) + 2 * nRows * (nColumns - 1);
    GLint *gridIndices = new GLint[m_gridIndexCount];
    int p = 0;

    for (int row = y * doubleColumns; row <= rowColLimit; row += doubleColumns) {
        for (int j = x * 2; j < doubleEndX; j += 2) {
            // Horizontal line
            gridIndices[p++] = row + j;
            gridIndices[p++] = row + j + 1;

            if (row < rowColLimit) {
                // Vertical line
                gridIndices[p++] = row + j;
                gridIndices[p++] = row + j + doubleColumns;
            }
        }
    }
    // The rightmost line separately, since there isn't double vertice
    for (int i = y * doubleColumns + doubleEndX - 1; i < rowColLimit; i += doubleColumns) {
        gridIndices[p++] = i;
        gridIndices[p++] = i  + doubleColumns;
    }

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, m_gridElementbuffer);
    glBufferData(GL_ELEMENT_ARRAY_BUFFER, m_gridIndexCount * sizeof(GLint),
                 gridIndices, GL_STATIC_DRAW);

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0);

    delete[] gridIndices;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 777, as _ZN13SurfaceObject13uploadBuffersEv
inline void SurfaceObject::uploadBuffers()
{
    QList<QVector2D> uvs; // Empty dummy
    createBuffers(m_vertices, uvs, m_normals, 0);
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 854, as _ZN13SurfaceObject14gridElementBufEv
inline GLuint SurfaceObject::gridElementBuf()
{
    if (!m_meshDataLoaded)
        qFatal("No loaded object");
    return m_gridElementbuffer;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 872, as _ZN13SurfaceObject14gridIndexCountEv
inline GLuint SurfaceObject::gridIndexCount()
{
    return m_gridIndexCount;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 877, as _ZN13SurfaceObject8vertexAtEii
inline QVector3D SurfaceObject::vertexAt(int column, int row)
{
    int pos = 0;
    if (m_surfaceType == Undefined || !m_vertices.size())
        return zeroVector;

    if (m_surfaceType == SurfaceFlat)
        pos = row * (m_columns * 2 - 2) + column * 2 - (column > 0);
    else
        pos = row * m_columns + column;
    return m_vertices.at(pos);
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 890, as _ZN13SurfaceObject5clearEv
inline void SurfaceObject::clear()
{
    m_gridIndexCount = 0;
    m_indexCount = 0;
    m_surfaceType = Undefined;
    m_vertices.clear();
    m_normals.clear();
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 899, as _ZN13SurfaceObject19createCoarseIndicesEPiRiiii
inline void SurfaceObject::createCoarseIndices(GLint *indices, int &p, int row, int upperRow, int j)
{
     if ((m_dataDimension == BothAscending) || (m_dataDimension == BothDescending)) {
        // Left triangle
        indices[p++] = row + j + 1;
        indices[p++] = upperRow + j;
        indices[p++] = row + j;

        // Right triangle
        indices[p++] = upperRow + j + 1;
        indices[p++] = upperRow + j;
        indices[p++] = row + j + 1;
    } else if (m_dataDimension == XDescending) {
        indices[p++] = upperRow + j;
        indices[p++] = upperRow + j + 1;
        indices[p++] = row + j;

        indices[p++] = row + j;
        indices[p++] = upperRow + j + 1;
        indices[p++] = row + j + 1;
    } else {
        // Left triangle
        indices[p++] = upperRow + j;
        indices[p++] = upperRow + j + 1;
        indices[p++] = row + j;

        // Right triangle
        indices[p++] = row + j;
        indices[p++] = upperRow + j + 1;
        indices[p++] = row + j + 1;
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 932, as _ZN13SurfaceObject13createNormalsERiiii
inline void SurfaceObject::createNormals(int &p, int row, int upperRow, int j)
{
    if ((m_dataDimension == BothAscending) || (m_dataDimension == BothDescending)) {
        m_normals[p++] = normal(m_vertices.at(row + j),
                                m_vertices.at(row + j + 1),
                                m_vertices.at(upperRow + j));

        m_normals[p++] = normal(m_vertices.at(row + j + 1),
                                m_vertices.at(upperRow + j + 1),
                                m_vertices.at(upperRow + j));
    } else if (m_dataDimension == XDescending) {
        m_normals[p++] = normal(m_vertices.at(row + j),
                                m_vertices.at(upperRow + j),
                                m_vertices.at(upperRow + j + 1));

        m_normals[p++] = normal(m_vertices.at(row + j + 1),
                                m_vertices.at(row + j),
                                m_vertices.at(upperRow + j + 1));
    } else {
        m_normals[p++] = normal(m_vertices.at(row + j),
                                m_vertices.at(upperRow + j),
                                m_vertices.at(upperRow + j + 1));

        m_normals[p++] = normal(m_vertices.at(row + j + 1),
                                m_vertices.at(row + j),
                                m_vertices.at(upperRow + j + 1));
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 109, as _ZN13SurfaceObject26createSmoothNormalBodyLineERii
inline void SurfaceObject::createSmoothNormalBodyLine(int &totalIndex, int column)
{
    int colLimit = m_columns - 1;

    if (m_dataDimension == BothAscending) {
        int end = colLimit + column;
        for (int j = column; j < end; j++) {
            m_normals[totalIndex++] = normal(m_vertices.at(j),
                                             m_vertices.at(j + 1),
                                             m_vertices.at(j + m_columns));
        }
        m_normals[totalIndex++] = normal(m_vertices.at(end),
                                         m_vertices.at(end + m_columns),
                                         m_vertices.at(end - 1));
    } else if (m_dataDimension == XDescending) {
        m_normals[totalIndex++] = normal(m_vertices.at(column),
                                         m_vertices.at(column + m_columns),
                                         m_vertices.at(column + 1));
        int end = column + m_columns;
        for (int j = column + 1; j < end; j++) {
            m_normals[totalIndex++] = normal(m_vertices.at(j),
                                             m_vertices.at(j - 1),
                                             m_vertices.at(j + m_columns));
        }
    } else if (m_dataDimension == ZDescending) {
        int end = colLimit + column;
        for (int j = column; j < end; j++) {
            m_normals[totalIndex++] = normal(m_vertices.at(j),
                                             m_vertices.at(j + 1),
                                             m_vertices.at(j - m_columns));
        }
        m_normals[totalIndex++] = normal(m_vertices.at(end),
                                         m_vertices.at(end - m_columns),
                                         m_vertices.at(end - 1));
    } else { // BothDescending
        m_normals[totalIndex++] = normal(m_vertices.at(column),
                                         m_vertices.at(column - m_columns),
                                         m_vertices.at(column + 1));
        int end = column + m_columns;
        for (int j = column + 1; j < end; j++) {
            m_normals[totalIndex++] = normal(m_vertices.at(j),
                                             m_vertices.at(j - 1),
                                             m_vertices.at(j - m_columns));
        }
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 156, as _ZN13SurfaceObject27createSmoothNormalUpperLineERi
inline void SurfaceObject::createSmoothNormalUpperLine(int &totalIndex)
{
    if (m_dataDimension == BothAscending) {
        int lineEnd = m_rows * m_columns - 1;
        for (int j = (m_rows - 1) * m_columns; j < lineEnd; j++) {
            m_normals[totalIndex++] = normal(m_vertices.at(j),
                                             m_vertices.at(j - m_columns),
                                             m_vertices.at(j + 1));
        }
        m_normals[totalIndex++] = normal(m_vertices.at(lineEnd),
                                         m_vertices.at(lineEnd - 1),
                                         m_vertices.at(lineEnd - m_columns));
    } else if (m_dataDimension == XDescending) {
        int lineStart = (m_rows - 1) * m_columns;
        int lineEnd = m_rows * m_columns;
        m_normals[totalIndex++] = normal(m_vertices.at(lineStart),
                                         m_vertices.at(lineStart + 1),
                                         m_vertices.at(lineStart - m_columns));
        for (int j = lineStart + 1; j < lineEnd; j++) {
            m_normals[totalIndex++] = normal(m_vertices.at(j),
                                             m_vertices.at(j - m_columns),
                                             m_vertices.at(j - 1));
        }
    } else if (m_dataDimension == ZDescending) {
        int colLimit = m_columns - 1;
        for (int j = 0; j < colLimit; j++) {
            m_normals[totalIndex++] = normal(m_vertices.at(j),
                                             m_vertices.at(j + m_columns),
                                             m_vertices.at(j + 1));
        }
        m_normals[totalIndex++] = normal(m_vertices.at(colLimit),
                                         m_vertices.at(colLimit - 1),
                                         m_vertices.at(colLimit + m_columns));
    } else { // BothDescending
        m_normals[totalIndex++] = normal(m_vertices.at(0),
                                         m_vertices.at(1),
                                         m_vertices.at(m_columns));
        for (int j = 1; j < m_columns; j++) {
            m_normals[totalIndex++] = normal(m_vertices.at(j),
                                             m_vertices.at(j + m_columns),
                                             m_vertices.at(j - 1));
        }
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 201, as _ZN13SurfaceObject30createSmoothNormalBodyLineItemEii
inline QVector3D SurfaceObject::createSmoothNormalBodyLineItem(int x, int y)
{
    int p = y * m_columns + x;
    if (m_dataDimension == BothAscending) {
        if (x < m_columns - 1) {
            return normal(m_vertices.at(p), m_vertices.at(p + 1),
                          m_vertices.at(p + m_columns));
        } else {
            return normal(m_vertices.at(p), m_vertices.at(p + m_columns),
                          m_vertices.at(p - 1));
        }
    } else if (m_dataDimension == XDescending) {
        if (x == 0) {
            return normal(m_vertices.at(p), m_vertices.at(p + m_columns),
                          m_vertices.at(p + 1));
        } else {
            return normal(m_vertices.at(p), m_vertices.at(p - 1),
                          m_vertices.at(p + m_columns));
        }
    } else if (m_dataDimension == ZDescending) {
        if (x < m_columns - 1) {
            return normal(m_vertices.at(p), m_vertices.at(p + 1),
                          m_vertices.at(p - m_columns));
        } else {
            return normal(m_vertices.at(p), m_vertices.at(p - m_columns),
                          m_vertices.at(p - 1));
        }
    } else { // BothDescending
        if (x == 0) {
            return normal(m_vertices.at(p), m_vertices.at(p - m_columns),
                          m_vertices.at(p + 1));
        } else {
            return normal(m_vertices.at(p), m_vertices.at(p - 1),
                          m_vertices.at(p - m_columns));
        }
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 239, as _ZN13SurfaceObject31createSmoothNormalUpperLineItemEii
inline QVector3D SurfaceObject::createSmoothNormalUpperLineItem(int x, int y)
{
    int p = y * m_columns + x;
    if (m_dataDimension == BothAscending) {
        if (x < m_columns - 1) {
            return normal(m_vertices.at(p), m_vertices.at(p - m_columns),
                          m_vertices.at(p + 1));
        } else {
            return normal(m_vertices.at(p), m_vertices.at(p - 1),
                          m_vertices.at(p - m_columns));
        }
    } else if (m_dataDimension == XDescending) {
        if (x == 0) {
            return normal(m_vertices.at(p), m_vertices.at(p + 1),
                          m_vertices.at(p - m_columns));
        } else {
            return normal(m_vertices.at(p), m_vertices.at(p - m_columns),
                          m_vertices.at(p - 1));
        }
    } else if (m_dataDimension == ZDescending) {
        if (x < m_columns - 1) {
            return normal(m_vertices.at(p), m_vertices.at(p + m_columns),
                          m_vertices.at(p + 1));
        } else {
            return normal(m_vertices.at(p), m_vertices.at(p - 1),
                          m_vertices.at(p + m_columns));
        }
    } else { // BothDescending
        if (x == 0) {
            return normal(m_vertices.at(0), m_vertices.at(1),
                          m_vertices.at(m_columns));
        } else {
            return normal(m_vertices.at(p), m_vertices.at(p + m_columns),
                          m_vertices.at(p - 1));
        }
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 961, as _ZN13SurfaceObject6normalERK9QVector3DS2_S2_
inline QVector3D SurfaceObject::normal(const QVector3D &a, const QVector3D &b, const QVector3D &c)
{
    QVector3D v1 = b - a;
    QVector3D v2 = c - a;
    QVector3D normal = QVector3D::crossProduct(v1, v2);

    return normal;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 783, as _ZN13SurfaceObject13createBuffersERK5QListI9QVector3DERKS0_I9QVector2DES4_PKi
inline void SurfaceObject::createBuffers(const QList<QVector3D> &vertices, const QList<QVector2D> &uvs,
                                  const QList<QVector3D> &normals, const GLint *indices)
{
    // Move to buffers
    glBindBuffer(GL_ARRAY_BUFFER, m_vertexbuffer);
    glBufferData(GL_ARRAY_BUFFER, vertices.size() * sizeof(QVector3D),
                 &vertices.at(0), GL_DYNAMIC_DRAW);

    glBindBuffer(GL_ARRAY_BUFFER, m_normalbuffer);
    glBufferData(GL_ARRAY_BUFFER, normals.size() * sizeof(QVector3D),
                 &normals.at(0), GL_DYNAMIC_DRAW);

    if (uvs.size()) {
        glBindBuffer(GL_ARRAY_BUFFER, m_uvbuffer);
        glBufferData(GL_ARRAY_BUFFER, uvs.size() * sizeof(QVector2D),
                     &uvs.at(0), GL_STATIC_DRAW);
    }

    if (indices) {
        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, m_elementbuffer);
        glBufferData(GL_ELEMENT_ARRAY_BUFFER, m_indexCount * sizeof(GLint),
                     indices, GL_STATIC_DRAW);
    }

    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0);
    glBindBuffer(GL_ARRAY_BUFFER, 0);

    m_meshDataLoaded = true;
}

//  from ../qtdatavis3d/src/datavisualization/utils/surfaceobject.cpp, line 813, as _ZN13SurfaceObject15checkDirectionsERK5QListIPS0_I16QSurfaceDataItemEE
inline void SurfaceObject::checkDirections(const QSurfaceDataArray &array)
{
    m_dataDimension = BothAscending;

    if (array.at(0)->at(0).x() > array.at(0)->at(array.at(0)->size() - 1).x())
        m_dataDimension |= XDescending;
    if (m_axisCacheX.reversed())
        m_dataDimension ^= XDescending;

    if (array.at(0)->at(0).z() > array.at(array.size() - 1)->at(0).z())
        m_dataDimension |= ZDescending;
    if (m_axisCacheZ.reversed())
        m_dataDimension ^= ZDescending;
}
//  -----------------------------------------------------------------------

//  A SurfaceObject that Python can take functions over in. Every SurfaceObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef GLuint (*CuteSurfaceObjectCall0)(const void *, int *);
class CuteSurfaceObject : public SurfaceObject {
public:
  using SurfaceObject::SurfaceObject;
  CuteSurfaceObject(const SurfaceObject & other) : SurfaceObject(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20AbstractObjectHelper5uvBufEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  GLuint SurfaceObject::uvBuf()
  GLuint uvBuf() override {
    if (taken[0]) {
      int handled = 0;
      CuteSurfaceObjectCall0 call = reinterpret_cast<CuteSurfaceObjectCall0>(taken[0]);
      GLuint given = call(this, &handled);
      if (handled) return given;
    }
    return SurfaceObject::uvBuf();
  }
};

//  SurfaceObject::SurfaceObject(Surface3DRenderer *renderer)
extern "C" Q_DECL_EXPORT
SurfaceObject *ritual_ZN13SurfaceObjectC1EP17Surface3DRenderer(
    Surface3DRenderer *renderer) {
  return new CuteSurfaceObject(renderer);
}

//  SurfaceObject::~SurfaceObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObjectD1Ev(SurfaceObject *self) {
  delete self;
}

//  void SurfaceObject::smoothUVs(const QSurfaceDataArray &dataArray, const
//      QSurfaceDataArray &modelArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject9smoothUVsERK5QListIPS0_I16QSurfaceDataItemEES6_(
    SurfaceObject *self,
    const QSurfaceDataArray *dataArray,
    const QSurfaceDataArray *modelArray) {
  self->smoothUVs(*dataArray, *modelArray);
}

//  void SurfaceObject::coarseUVs(const QSurfaceDataArray &dataArray, const
//      QSurfaceDataArray &modelArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject9coarseUVsERK5QListIPS0_I16QSurfaceDataItemEES6_(
    SurfaceObject *self,
    const QSurfaceDataArray *dataArray,
    const QSurfaceDataArray *modelArray) {
  self->coarseUVs(*dataArray, *modelArray);
}

//  void SurfaceObject::createSmoothIndices(int x, int y, int endX, int endY)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject19createSmoothIndicesEiiii(
    SurfaceObject *self,
    int x,
    int y,
    int endX,
    int endY) {
  self->createSmoothIndices(x, y, endX, endY);
}

//  void SurfaceObject::createCoarseSubSection(int x, int y, int columns, int
//      rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject22createCoarseSubSectionEiiii(
    SurfaceObject *self,
    int x,
    int y,
    int columns,
    int rows) {
  self->createCoarseSubSection(x, y, columns, rows);
}

//  void SurfaceObject::createSmoothGridlineIndices(int x, int y, int endX,
//      int endY)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject27createSmoothGridlineIndicesEiiii(
    SurfaceObject *self,
    int x,
    int y,
    int endX,
    int endY) {
  self->createSmoothGridlineIndices(x, y, endX, endY);
}

//  void SurfaceObject::createCoarseGridlineIndices(int x, int y, int endX,
//      int endY)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject27createCoarseGridlineIndicesEiiii(
    SurfaceObject *self,
    int x,
    int y,
    int endX,
    int endY) {
  self->createCoarseGridlineIndices(x, y, endX, endY);
}

//  void SurfaceObject::uploadBuffers()
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject13uploadBuffersEv(SurfaceObject *self) {
  self->uploadBuffers();
}

//  GLuint SurfaceObject::gridElementBuf()
extern "C" Q_DECL_EXPORT
GLuint ritual_ZN13SurfaceObject14gridElementBufEv(SurfaceObject *self) {
  return self->gridElementBuf();
}

//  GLuint SurfaceObject::uvBuf()
extern "C" Q_DECL_EXPORT
GLuint ritual_ZN13SurfaceObject5uvBufEv(SurfaceObject *self) {
  return self->uvBuf();
}

//  GLuint SurfaceObject::gridIndexCount()
extern "C" Q_DECL_EXPORT
GLuint ritual_ZN13SurfaceObject14gridIndexCountEv(SurfaceObject *self) {
  return self->gridIndexCount();
}

//  QVector3D SurfaceObject::vertexAt(int column, int row)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN13SurfaceObject8vertexAtEii(
    SurfaceObject *self,
    int column,
    int row) {
  return new QVector3D(self->vertexAt(column, row));
}

//  void SurfaceObject::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject5clearEv(SurfaceObject *self) {
  self->clear();
}

//  float SurfaceObject::minYValue() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13SurfaceObject9minYValueEv(const SurfaceObject *self) {
  return self->minYValue();
}

//  float SurfaceObject::maxYValue() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13SurfaceObject9maxYValueEv(const SurfaceObject *self) {
  return self->maxYValue();
}

//  void SurfaceObject::activateSurfaceTexture(bool value)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject22activateSurfaceTextureEb(
    SurfaceObject *self,
    bool value) {
  self->activateSurfaceTexture(value);
}

//  void SurfaceObject::setLineColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject12setLineColorERK6QColor(
    SurfaceObject *self,
    const QColor *color) {
  self->setLineColor(*color);
}

//  const QColor &SurfaceObject::wireframeColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK13SurfaceObject14wireframeColorEv(
    const SurfaceObject *self) {
  return new QColor(self->wireframeColor());
}

//  void SurfaceObject::createCoarseIndices(GLint *indices, int &p, int row,
//      int upperRow, int j)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject19createCoarseIndicesEPiRiiii(
    SurfaceObject *self,
    GLint *indices,
    int *p,
    int row,
    int upperRow,
    int j) {
  self->createCoarseIndices(indices, *p, row, upperRow, j);
}

//  void SurfaceObject::createNormals(int &p, int row, int upperRow, int j)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject13createNormalsERiiii(
    SurfaceObject *self,
    int *p,
    int row,
    int upperRow,
    int j) {
  self->createNormals(*p, row, upperRow, j);
}

//  void SurfaceObject::createSmoothNormalBodyLine(int &totalIndex, int
//      column)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject26createSmoothNormalBodyLineERii(
    SurfaceObject *self,
    int *totalIndex,
    int column) {
  self->createSmoothNormalBodyLine(*totalIndex, column);
}

//  void SurfaceObject::createSmoothNormalUpperLine(int &totalIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject27createSmoothNormalUpperLineERi(
    SurfaceObject *self,
    int *totalIndex) {
  self->createSmoothNormalUpperLine(*totalIndex);
}

//  QVector3D SurfaceObject::createSmoothNormalBodyLineItem(int x, int y)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN13SurfaceObject30createSmoothNormalBodyLineItemEii(
    SurfaceObject *self,
    int x,
    int y) {
  return new QVector3D(self->createSmoothNormalBodyLineItem(x, y));
}

//  QVector3D SurfaceObject::createSmoothNormalUpperLineItem(int x, int y)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN13SurfaceObject31createSmoothNormalUpperLineItemEii(
    SurfaceObject *self,
    int x,
    int y) {
  return new QVector3D(self->createSmoothNormalUpperLineItem(x, y));
}

//  QVector3D SurfaceObject::normal(const QVector3D &a, const QVector3D &b,
//      const QVector3D &c)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN13SurfaceObject6normalERK9QVector3DS2_S2_(
    SurfaceObject *self,
    const QVector3D *a,
    const QVector3D *b,
    const QVector3D *c) {
  return new QVector3D(self->normal(*a, *b, *c));
}

//  void SurfaceObject::createBuffers(const QList<QVector3D> &vertices, const
//      QList<QVector2D> &uvs, const QList<QVector3D> &normals, const GLint
//      *indices)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject13createBuffersERK5QListI9QVector3DERKS0_I9QVector2DES4_PKi(
    SurfaceObject *self,
    const QList<QVector3D> *vertices,
    const QList<QVector2D> *uvs,
    const QList<QVector3D> *normals,
    const GLint *indices) {
  self->createBuffers(*vertices, *uvs, *normals, indices);
}

//  void SurfaceObject::checkDirections(const QSurfaceDataArray &array)
extern "C" Q_DECL_EXPORT
void ritual_ZN13SurfaceObject15checkDirectionsERK5QListIPS0_I16QSurfaceDataItemEE(
    SurfaceObject *self,
    const QSurfaceDataArray *array) {
  self->checkDirections(*array);
}

//  a Python function taken by a CuteSurfaceObject, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_SurfaceObject(
    SurfaceObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteSurfaceObject *>(self)->take(key, call);
}

//  GLuint SurfaceObject::uvBuf()
extern "C" Q_DECL_EXPORT
GLuint ritual_own_ZN13SurfaceObject5uvBufEv(SurfaceObject *self) {
  return self->SurfaceObject::uvBuf();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  SurfaceObject::SurfaceObject(const SurfaceObject &other)
extern "C" Q_DECL_EXPORT
SurfaceObject *ritual_ZN13SurfaceObjectC1ERKS_(const SurfaceObject *other) {
  return new CuteSurfaceObject(*other);
}

//  reads the data member SurfaceType SurfaceObject::m_surfaceType
extern "C" Q_DECL_EXPORT
SurfaceObject::SurfaceType ritual_get_13SurfaceObject13m_surfaceType(
    SurfaceObject *self) {
  return self->m_surfaceType;
}

//  writes the data member SurfaceType SurfaceObject::m_surfaceType
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject13m_surfaceType(
    SurfaceObject *self,
    SurfaceObject::SurfaceType value) {
  self->m_surfaceType = value;
}

//  reads the data member int SurfaceObject::m_columns
extern "C" Q_DECL_EXPORT
int ritual_get_13SurfaceObject9m_columns(SurfaceObject *self) {
  return self->m_columns;
}

//  writes the data member int SurfaceObject::m_columns
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject9m_columns(SurfaceObject *self, int value) {
  self->m_columns = value;
}

//  reads the data member int SurfaceObject::m_rows
extern "C" Q_DECL_EXPORT
int ritual_get_13SurfaceObject6m_rows(SurfaceObject *self) {
  return self->m_rows;
}

//  writes the data member int SurfaceObject::m_rows
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject6m_rows(SurfaceObject *self, int value) {
  self->m_rows = value;
}

//  reads the data member GLuint SurfaceObject::m_gridElementbuffer
extern "C" Q_DECL_EXPORT
GLuint ritual_get_13SurfaceObject19m_gridElementbuffer(SurfaceObject *self) {
  return self->m_gridElementbuffer;
}

//  writes the data member GLuint SurfaceObject::m_gridElementbuffer
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject19m_gridElementbuffer(
    SurfaceObject *self,
    GLuint value) {
  self->m_gridElementbuffer = value;
}

//  reads the data member GLuint SurfaceObject::m_gridIndexCount
extern "C" Q_DECL_EXPORT
GLuint ritual_get_13SurfaceObject16m_gridIndexCount(SurfaceObject *self) {
  return self->m_gridIndexCount;
}

//  writes the data member GLuint SurfaceObject::m_gridIndexCount
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject16m_gridIndexCount(
    SurfaceObject *self,
    GLuint value) {
  self->m_gridIndexCount = value;
}

//  reads the data member QList<QVector3D> SurfaceObject::m_vertices
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_13SurfaceObject10m_vertices(
    SurfaceObject *self) {
  return &self->m_vertices;
}

//  writes the data member QList<QVector3D> SurfaceObject::m_vertices
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject10m_vertices(
    SurfaceObject *self,
    const QList<QVector3D> *value) {
  self->m_vertices = *value;
}

//  reads the data member QList<QVector3D> SurfaceObject::m_normals
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_13SurfaceObject9m_normals(SurfaceObject *self) {
  return &self->m_normals;
}

//  writes the data member QList<QVector3D> SurfaceObject::m_normals
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject9m_normals(
    SurfaceObject *self,
    const QList<QVector3D> *value) {
  self->m_normals = *value;
}

//  reads the data member AxisRenderCache & SurfaceObject::m_axisCacheX
extern "C" Q_DECL_EXPORT
AxisRenderCache *ritual_get_13SurfaceObject12m_axisCacheX(
    SurfaceObject *self) {
  return &(self->m_axisCacheX);
}

//  reads the data member AxisRenderCache & SurfaceObject::m_axisCacheY
extern "C" Q_DECL_EXPORT
AxisRenderCache *ritual_get_13SurfaceObject12m_axisCacheY(
    SurfaceObject *self) {
  return &(self->m_axisCacheY);
}

//  reads the data member AxisRenderCache & SurfaceObject::m_axisCacheZ
extern "C" Q_DECL_EXPORT
AxisRenderCache *ritual_get_13SurfaceObject12m_axisCacheZ(
    SurfaceObject *self) {
  return &(self->m_axisCacheZ);
}

//  reads the data member Surface3DRenderer * SurfaceObject::m_renderer
extern "C" Q_DECL_EXPORT
Surface3DRenderer *ritual_get_13SurfaceObject10m_renderer(
    SurfaceObject *self) {
  return self->m_renderer;
}

//  writes the data member Surface3DRenderer * SurfaceObject::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject10m_renderer(
    SurfaceObject *self,
    Surface3DRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member float SurfaceObject::m_minY
extern "C" Q_DECL_EXPORT
float ritual_get_13SurfaceObject6m_minY(SurfaceObject *self) {
  return self->m_minY;
}

//  writes the data member float SurfaceObject::m_minY
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject6m_minY(SurfaceObject *self, float value) {
  self->m_minY = value;
}

//  reads the data member float SurfaceObject::m_maxY
extern "C" Q_DECL_EXPORT
float ritual_get_13SurfaceObject6m_maxY(SurfaceObject *self) {
  return self->m_maxY;
}

//  writes the data member float SurfaceObject::m_maxY
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject6m_maxY(SurfaceObject *self, float value) {
  self->m_maxY = value;
}

//  reads the data member GLuint SurfaceObject::m_uvTextureBuffer
extern "C" Q_DECL_EXPORT
GLuint ritual_get_13SurfaceObject17m_uvTextureBuffer(SurfaceObject *self) {
  return self->m_uvTextureBuffer;
}

//  writes the data member GLuint SurfaceObject::m_uvTextureBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject17m_uvTextureBuffer(
    SurfaceObject *self,
    GLuint value) {
  self->m_uvTextureBuffer = value;
}

//  reads the data member bool SurfaceObject::m_returnTextureBuffer
extern "C" Q_DECL_EXPORT
bool ritual_get_13SurfaceObject21m_returnTextureBuffer(SurfaceObject *self) {
  return self->m_returnTextureBuffer;
}

//  writes the data member bool SurfaceObject::m_returnTextureBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject21m_returnTextureBuffer(
    SurfaceObject *self,
    bool value) {
  self->m_returnTextureBuffer = value;
}

//  reads the data member SurfaceObject::DataDimensions
//      SurfaceObject::m_dataDimension
extern "C" Q_DECL_EXPORT
int ritual_get_13SurfaceObject15m_dataDimension(SurfaceObject *self) {
  return static_cast<int>(self->m_dataDimension.toInt());
}

//  writes the data member SurfaceObject::DataDimensions
//      SurfaceObject::m_dataDimension
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject15m_dataDimension(
    SurfaceObject *self,
    int value) {
  self->m_dataDimension = QFlags<SurfaceObject::DataDimension>::fromInt(value);
}

//  reads the data member SurfaceObject::DataDimensions
//      SurfaceObject::m_oldDataDimension
extern "C" Q_DECL_EXPORT
int ritual_get_13SurfaceObject18m_oldDataDimension(SurfaceObject *self) {
  return static_cast<int>(self->m_oldDataDimension.toInt());
}

//  writes the data member SurfaceObject::DataDimensions
//      SurfaceObject::m_oldDataDimension
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject18m_oldDataDimension(
    SurfaceObject *self,
    int value) {
  self->m_oldDataDimension = QFlags<SurfaceObject::DataDimension>::fromInt(value);
}

//  reads the data member QColor SurfaceObject::m_wireframeColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_13SurfaceObject16m_wireframeColor(SurfaceObject *self) {
  return &self->m_wireframeColor;
}

//  writes the data member QColor SurfaceObject::m_wireframeColor
extern "C" Q_DECL_EXPORT
void ritual_set_13SurfaceObject16m_wireframeColor(
    SurfaceObject *self,
    const QColor *value) {
  self->m_wireframeColor = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of SurfaceObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_SurfaceObject() {
  return new QMetaType(QMetaType::fromType<SurfaceObject>());
}
